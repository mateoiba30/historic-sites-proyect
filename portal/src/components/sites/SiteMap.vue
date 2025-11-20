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
}

const props = defineProps<Props>()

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

const renderMarker = () => {
  if (!mapInstance.value || !hasCoordinates.value) return

  const coordinates: L.LatLngTuple = [Number(props.lat), Number(props.lon)]

  if (!markerInstance.value) {
    markerInstance.value = L.marker(coordinates, {
      title: props.name,
      riseOnHover: true,
    }).addTo(mapInstance.value as L.Map)
  } else {
    markerInstance.value.setLatLng(coordinates)
  }

  const tooltipText = props.shortDescription?.trim() || 'Ubicación del sitio histórico'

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

  // verificar si dejamos el popup
  /*
  markerInstance.value
    .bindPopup(`<strong>${props.name}</strong><br/><span>${tooltipText}</span>`, {
      closeButton: false,
      autoClose: false,
    })
    .openPopup()
  */
}

const initializeMap = () => {
  if (!mapContainerRef.value || !hasCoordinates.value) return

  if (!mapInstance.value) {
    mapInstance.value = L.map(mapContainerRef.value, {
      zoomControl: true,
      scrollWheelZoom: false,
      attributionControl: true,
    })

    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
      attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>',
    }).addTo(mapInstance.value as L.Map)
  }

  const coordinates: L.LatLngTuple = [Number(props.lat), Number(props.lon)]
  mapInstance.value.setView(coordinates, DEFAULT_ZOOM)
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
  if (hasCoordinates.value) {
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
    if (!hasCoordinates.value) {
      teardownMap()
      return
    }
    scheduleMapUpdate()
  },
)
</script>

<template>
  <section class="mb-8" aria-labelledby="site-map-title">
    <Text variant="h2" as="h3" class="mb-3">Ubicación</Text>

    <template v-if="hasCoordinates">
      <div
        ref="mapContainerRef"
        class="w-full rounded-md border border-border overflow-hidden"
        style="height: 400px"
        role="presentation"
        aria-label="Mapa con la ubicación del sitio"
      />
      <Text variant="muted-sm" class="mt-1.5">
        Ubicación aproximada dentro de la localidad mostrada.</Text
      >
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
