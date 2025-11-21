<script setup lang="ts">
import { computed, nextTick, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import L from 'leaflet'
import Text from '@/components/Text.vue'
import type { Site } from '@/api/_generated'
import { useRouter } from 'vue-router'

import markerIcon2xUrl from 'leaflet/dist/images/marker-icon-2x.png'
import markerIconUrl from 'leaflet/dist/images/marker-icon.png'
import markerShadowUrl from 'leaflet/dist/images/marker-shadow.png'

interface Props {
  lat?: number | null
  lon?: number | null
  name: string
  shortDescription?: string | null
  interactive?: boolean
  nearbySites?: Site[]
}

const props = withDefaults(defineProps<Props>(), {
  interactive: false
})

const emit = defineEmits<{
  'location-change': [{ lat: number; lon: number }]
}>()

const router = useRouter()
const mapContainerRef = ref<HTMLElement | null>(null)
const mapInstance = ref<L.Map | null>(null)
const markerInstance = ref<L.Marker | null>(null)
const nearbyMarkers = ref<L.Marker[]>([])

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

const removeNearbyMarkers = () => {
  nearbyMarkers.value.forEach(marker => marker.remove())
  nearbyMarkers.value = []
}

const renderNearbyMarkers = () => {
  if (!mapInstance.value || !props.nearbySites || props.nearbySites.length === 0) {
    removeNearbyMarkers()
    return
  }

  // Remover marcadores existentes
  removeNearbyMarkers()

  // Crear marcadores para cada sitio cercano
  props.nearbySites.forEach(site => {
    if (site.lat != null && site.lon != null && !isNaN(site.lat) && !isNaN(site.lon)) {
      const coordinates: L.LatLngTuple = [site.lat, site.lon]
      const marker = L.marker(coordinates, {
        icon: defaultMarkerIcon,
        title: site.name,
        riseOnHover: true,
        draggable: false,
      }).addTo(mapInstance.value as L.Map)

      // Agregar tooltip con información del sitio
      const tooltipText = site.short_description?.trim() || 'Sitio histórico'
      marker.bindTooltip(
        `<p class="truncate" style="max-width: max(60ch, 150px);"><strong>${site.name}</strong><br/><span>${tooltipText}</span></p>`,
        {
          direction: 'top',
          opacity: 0.9,
          sticky: true,
        }
      )

      // Agregar evento de click para navegar al sitio
      marker.on('click', () => {
        router.push({ name: 'sites.show', params: { id: site.id } })
      })

      nearbyMarkers.value.push(marker)
    }
  })
  
  // Ajustar la vista después de agregar los marcadores
  nextTick(() => {
    adjustMapBounds()
  })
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
      icon: defaultMarkerIcon,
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
          // NO ajustar la vista cuando el usuario arrastra el marcador
        }
      })
    }
  } else {
    // Solo actualizar la posición del marcador sin ajustar la vista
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
  // Si no es interactivo, mostrar si hay coordenadas o si hay sitios cercanos
  if (!props.interactive && !hasCoordinates.value && (!props.nearbySites || props.nearbySites.length === 0)) return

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
          // Si ya existe el marcador, moverlo sin ajustar la vista
          markerInstance.value.setLatLng(e.latlng)
        } else {
          // Si no existe, crearlo
          markerInstance.value = L.marker(e.latlng, {
            icon: defaultMarkerIcon,
            title: props.name,
            riseOnHover: true,
            draggable: true,
          }).addTo(mapInstance.value as L.Map)

          markerInstance.value.on('dragend', () => {
            if (markerInstance.value) {
              const position = markerInstance.value.getLatLng()
              emit('location-change', { lat: position.lat, lon: position.lng })
              // NO ajustar la vista cuando el usuario arrastra el marcador
            }
          })
        }
        emit('location-change', { lat: e.latlng.lat, lon: e.latlng.lng })
        // NO ajustar la vista cuando el usuario hace clic para mover el marcador
      })
    }
  }

  mapInstance.value.invalidateSize()
  renderMarker()
  renderNearbyMarkers()
  
  // Ajustar la vista solo si no hay marcador interactivo o si es la primera vez
  // No ajustar cuando el usuario mueve el marcador interactivo
  if (!props.interactive || !markerInstance.value) {
    nextTick(() => {
      adjustMapBounds()
    })
  } else if (props.interactive && nearbyMarkers.value.length > 0) {
    // Si es interactivo y hay sitios cercanos, ajustar solo una vez al inicio
    nextTick(() => {
      adjustMapBounds()
    })
  }
}

const adjustMapBounds = () => {
  if (!mapInstance.value) return
  
  const bounds: L.LatLngBounds = L.latLngBounds([])
  let hasBounds = false

  // Agregar el marcador principal si existe
  if (markerInstance.value) {
    bounds.extend(markerInstance.value.getLatLng())
    hasBounds = true
  }

  // Agregar todos los marcadores de sitios cercanos
  nearbyMarkers.value.forEach(marker => {
    bounds.extend(marker.getLatLng())
    hasBounds = true
  })

  // Si hay marcadores, ajustar la vista para mostrarlos todos
  if (hasBounds) {
    // Si solo hay el marcador principal y no hay sitios cercanos, usar zoom por defecto
    if (markerInstance.value && nearbyMarkers.value.length === 0) {
      const coordinates: L.LatLngTuple = [Number(props.lat), Number(props.lon)]
      mapInstance.value.setView(coordinates, DEFAULT_ZOOM)
    } else {
      // Si hay múltiples marcadores (principal + cercanos o solo cercanos), ajustar para mostrarlos todos
      mapInstance.value.fitBounds(bounds, { padding: [50, 50], maxZoom: 15 })
    }
  } else if (props.interactive && !hasCoordinates.value) {
    // Si no hay marcadores y es interactivo sin coordenadas, mostrar vista por defecto
    const defaultCoordinates: L.LatLngTuple = [DEFAULT_LAT, DEFAULT_LON]
    mapInstance.value.setView(defaultCoordinates, DEFAULT_ZOOM)
  } else if (!hasCoordinates.value && nearbyMarkers.value.length === 0 && props.nearbySites && props.nearbySites.length > 0) {
    // Si hay sitios cercanos pero aún no se han renderizado los marcadores, esperar un momento
    // Esto se manejará en renderNearbyMarkers
  }
}

const teardownMap = () => {
  removeMarker()
  removeNearbyMarkers()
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
  // Si no es interactivo, inicializar si hay coordenadas o sitios cercanos
  if (props.interactive || hasCoordinates.value || (props.nearbySites && props.nearbySites.length > 0)) {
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
    // Si no es interactivo y no hay coordenadas ni sitios cercanos, destruir el mapa
    if (!props.interactive && !hasCoordinates.value && (!props.nearbySites || props.nearbySites.length === 0)) {
      teardownMap()
      return
    }
    // Si es interactivo o hay sitios cercanos, actualizar el mapa
    scheduleMapUpdate()
  },
)

watch(
  () => props.nearbySites,
  () => {
    if (mapInstance.value) {
      renderNearbyMarkers()
    }
  },
  { deep: true }
)
</script>

<template>
  <section class="mb-8" aria-labelledby="site-map-title">
    <Text v-if="!interactive" variant="h2" as="h3" class="mb-3">Ubicación</Text>

    <template v-if="interactive || hasCoordinates || (nearbySites && nearbySites.length > 0)">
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
