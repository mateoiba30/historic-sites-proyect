<script setup lang="ts">
import { computed, nextTick, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import L from 'leaflet'
import Text from '@/components/Text.vue'

import markerIcon2xUrl from 'leaflet/dist/images/marker-icon-2x.png'
import markerIconUrl from 'leaflet/dist/images/marker-icon.png'
import markerShadowUrl from 'leaflet/dist/images/marker-shadow.png'

interface Props {
  lat?: number | null
  lon?: number | null
  name: string
  shortDescription?: string | null
  interactive?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  interactive: false
})

const emit = defineEmits<{
  'location-change': [{ lat: number; lon: number }]
}>()

const mapContainerRef = ref<HTMLElement | null>(null)
const mapInstance = ref<L.Map | null>(null)
const markerInstance = ref<L.Marker | null>(null)

const hasCoordinates = computed(
  () =>
    typeof props.lat === 'number' &&
    !Number.isNaN(props.lat) &&
    typeof props.lon === 'number' &&
    !Number.isNaN(props.lon),
)

const DEFAULT_ZOOM = 14
const DEFAULT_LAT = -34.9215
const DEFAULT_LON = -57.9545

const defaultMarkerIcon = L.icon({
  iconRetinaUrl: markerIcon2xUrl,
  iconUrl: markerIconUrl,
  shadowUrl: markerShadowUrl,
  iconSize: [25, 41],
  iconAnchor: [12, 41],
  popupAnchor: [1, -34],
  shadowSize: [41, 41],
})

L.Marker.prototype.options.icon = defaultMarkerIcon

const removeMarker = () => {
  if (markerInstance.value) {
    markerInstance.value.remove()
    markerInstance.value = null
  }
}

const renderMarker = () => {
  if (!mapInstance.value) return

  // Si no hay coordenadas, remover el marcador si existe
  if (!hasCoordinates.value) {
    removeMarker()
    return
  }

  const coordinates: L.LatLngTuple = [Number(props.lat), Number(props.lon)]

  if (!markerInstance.value) {
    markerInstance.value = L.marker(coordinates, {
      title: props.name,
      riseOnHover: true,
      draggable: props.interactive,
    }).addTo(mapInstance.value as L.Map)

    // Si es interactivo, permitir mover el marcador
    if (props.interactive) {
      markerInstance.value.on('dragend', () => {
        if (markerInstance.value) {
          const position = markerInstance.value.getLatLng()
          emit('location-change', { lat: position.lat, lon: position.lng })
        }
      })
    }
  } else {
    markerInstance.value.setLatLng(coordinates)
  }

  const tooltipText = props.shortDescription?.trim() || 'Ubicación del sitio histórico'

  if (!props.interactive) {
    markerInstance.value
      .bindTooltip(
        `<p class="truncate" style="max-width: max(60ch, 150px); "><strong>${props.name}</strong><br/><span>${tooltipText}</span></p>`,
        {
          direction: 'top',
          opacity: 0.9,
          sticky: true,
        },
      )
      .openTooltip()
  }
}

const initializeMap = () => {
  if (!mapContainerRef.value) return

  // Si es interactivo, siempre mostrar el mapa (incluso sin coordenadas)
  // Si no es interactivo, solo mostrar si hay coordenadas
  if (!props.interactive && !hasCoordinates.value) return

  if (!mapInstance.value) {
    mapInstance.value = L.map(mapContainerRef.value, {
      zoomControl: true,
      scrollWheelZoom: props.interactive,
      attributionControl: true,
    })

    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
      attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>',
    }).addTo(mapInstance.value as L.Map)

    // Si es interactivo, permitir clicks en el mapa para crear/mover el marcador
    if (props.interactive) {
      mapInstance.value.on('click', (e: L.LeafletMouseEvent) => {
        if (markerInstance.value) {
          // Si ya existe el marcador, moverlo
          markerInstance.value.setLatLng(e.latlng)
        } else {
          // Si no existe, crearlo
          markerInstance.value = L.marker(e.latlng, {
            title: props.name,
            riseOnHover: true,
            draggable: true,
          }).addTo(mapInstance.value as L.Map)

          markerInstance.value.on('dragend', () => {
            if (markerInstance.value) {
              const position = markerInstance.value.getLatLng()
              emit('location-change', { lat: position.lat, lon: position.lng })
            }
          })
        }
        emit('location-change', { lat: e.latlng.lat, lon: e.latlng.lng })
      })
    }
  }

  // Actualizar la vista del mapa (tanto si es nuevo como si ya existe)
  if (hasCoordinates.value) {
    const coordinates: L.LatLngTuple = [Number(props.lat), Number(props.lon)]
    mapInstance.value.setView(coordinates, DEFAULT_ZOOM)
  } else if (props.interactive) {
    // Si es interactivo y no hay coordenadas, mostrar vista por defecto
    const defaultCoordinates: L.LatLngTuple = [DEFAULT_LAT, DEFAULT_LON]
    mapInstance.value.setView(defaultCoordinates, DEFAULT_ZOOM)
  }

  mapInstance.value.invalidateSize()
  renderMarker()
}

const teardownMap = () => {
  markerInstance.value?.remove()
  markerInstance.value = null
  mapInstance.value?.remove()
  mapInstance.value = null
}

const scheduleMapUpdate = () => {
  nextTick(() => {
    initializeMap()
  })
}

onMounted(() => {
  // Si es interactivo, siempre inicializar el mapa
  // Si no es interactivo, solo si hay coordenadas
  if (props.interactive || hasCoordinates.value) {
    scheduleMapUpdate()
  }
  window.addEventListener('resize', scheduleMapUpdate)
})

onBeforeUnmount(() => {
  window.removeEventListener('resize', scheduleMapUpdate)
  teardownMap()
})

watch(
  () => [props.lat, props.lon],
  () => {
    // Si no es interactivo y no hay coordenadas, destruir el mapa
    if (!props.interactive && !hasCoordinates.value) {
      teardownMap()
      return
    }
    // Si es interactivo, actualizar el mapa (puede estar sin marcador)
    scheduleMapUpdate()
  },
)
</script>

<template>
  <section class="mb-8" aria-labelledby="site-map-title">
    <Text v-if="!interactive" variant="h2" as="h3" class="mb-3">Ubicación</Text>

    <template v-if="interactive || hasCoordinates">
      <div
        ref="mapContainerRef"
        class="w-full rounded-md border border-border overflow-hidden"
        style="height: 400px"
        role="presentation"
        aria-label="Mapa con la ubicación del sitio"
      />
      <Text variant="muted-sm" class="mt-1.5">
        <template v-if="interactive">
          <template v-if="hasCoordinates">
            Haz clic en el mapa para mover el marcador. También puedes arrastrarlo.
          </template>
          <template v-else>
            Haz clic en el mapa para seleccionar una ubicación.
          </template>
        </template>
        <template v-else>
          Ubicación aproximada dentro de la localidad mostrada.
        </template>
      </Text>
    </template>
    <div v-else class="text-center py-8">
      <Text variant="muted">Aún no hay coordenadas disponibles para este sitio.</Text>
    </div>
  </section>
</template>

<style scoped>
.leaflet-container {
  width: 100%;
  height: 100%;
}
</style>
