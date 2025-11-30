<script setup lang="ts">
import type { Site } from '@/api/_generated'

import { computed, nextTick, onBeforeUnmount, onMounted, ref, watch } from 'vue'

import L from 'leaflet'
import markerIcon2xUrl from 'leaflet/dist/images/marker-icon-2x.png'
import markerIconUrl from 'leaflet/dist/images/marker-icon.png'
import markerShadowUrl from 'leaflet/dist/images/marker-shadow.png'
import { useRouter } from 'vue-router'

import Text from '@/components/Text.vue'

// ============================================================================
// TYPES & INTERFACES
// ============================================================================

interface Props {
  lat?: number | null
  lon?: number | null
  name: string
  shortDescription?: string | null
  interactive?: boolean
  nearbySites?: Site[]
  radius?: number | null // Radio en kilómetros para mostrar el círculo de búsqueda
}

const props = withDefaults(defineProps<Props>(), {
  interactive: false,
})

const emit = defineEmits<{
  'location-change': [{ lat: number; lon: number }]
}>()

// ============================================================================
// CONSTANTS
// ============================================================================

const DEFAULT_ZOOM = 14
const DEFAULT_LAT = -34.9215
const DEFAULT_LON = -57.9545

const RADIUS_CIRCLE_STYLE = {
  color: '#3b82f6', // Azul
  fillColor: '#3b82f6',
  fillOpacity: 0.2,
  weight: 2,
  opacity: 0.6,
} as const

// ============================================================================
// COMPOSABLES & ROUTER
// ============================================================================

const router = useRouter()

// ============================================================================
// REFS & STATE
// ============================================================================

const mapContainerRef = ref<HTMLElement | null>(null)
const mapInstance = ref<L.Map | null>(null)
const markerInstance = ref<L.Marker | null>(null)
const radiusCircle = ref<L.Circle | null>(null)
const nearbyMarkers = ref<L.Marker[]>([])
const markersBySiteId = ref<Map<number, L.Marker>>(new Map())
const hasUserMovedMap = ref(false)

// ============================================================================
// COMPUTED PROPERTIES
// ============================================================================

const hasCoordinates = computed(
  () =>
    typeof props.lat === 'number' &&
    !Number.isNaN(props.lat) &&
    typeof props.lon === 'number' &&
    !Number.isNaN(props.lon),
)

const nearbySitesKey = computed(() => {
  if (!props.nearbySites || props.nearbySites.length === 0) return ''
  return props.nearbySites
    .filter(
      (site) =>
        site.lat != null &&
        site.lon != null &&
        !isNaN(site.lat) &&
        !isNaN(site.lon),
    )
    .map((site) => `${site.id}:${site.lat}:${site.lon}`)
    .sort()
    .join('|')
})

// ============================================================================
// MARKER ICON CONFIGURATION
// ============================================================================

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

// ============================================================================
// CLEANUP FUNCTIONS
// ============================================================================

const removeMarker = () => {
  if (markerInstance.value) {
    markerInstance.value.remove()
    markerInstance.value = null
  }
}

const removeRadiusCircle = () => {
  if (radiusCircle.value) {
    radiusCircle.value.remove()
    radiusCircle.value = null
  }
}

const removeNearbyMarkers = () => {
  nearbyMarkers.value.forEach((marker) => marker.remove())
  nearbyMarkers.value = []
  markersBySiteId.value.clear()
}

const teardownMap = () => {
  removeMarker()
  removeRadiusCircle()
  removeNearbyMarkers()
  mapInstance.value?.remove()
  mapInstance.value = null
  hasUserMovedMap.value = false
}

// ============================================================================
// RENDERING FUNCTIONS
// ============================================================================

const renderMarker = () => {
  if (!mapInstance.value) return

  // Si no hay coordenadas, remover el marcador si existe
  if (!hasCoordinates.value) {
    removeMarker()
    return
  }

  // Si es interactivo y hay un radio definido, no mostrar el pin (solo el círculo)
  if (props.interactive && props.radius && props.radius > 0) {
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
        }
      })
    }
  } else {
    // Solo actualizar la posición del marcador sin ajustar la vista
    markerInstance.value.setLatLng(coordinates)
  }

  const tooltipText =
    props.shortDescription?.trim() || 'Ubicación del sitio histórico'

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

const renderRadiusCircle = () => {
  if (!mapInstance.value) return

  // Solo mostrar el círculo si es interactivo, hay coordenadas y hay un radio definido
  if (
    !props.interactive ||
    !hasCoordinates.value ||
    !props.radius ||
    props.radius <= 0
  ) {
    removeRadiusCircle()
    return
  }

  const coordinates: L.LatLngTuple = [Number(props.lat), Number(props.lon)]
  // Convertir kilómetros a metros (Leaflet usa metros para el radio)
  const radiusInMeters = props.radius * 1000

  if (!radiusCircle.value) {
    // Crear el círculo con estilo visual
    radiusCircle.value = L.circle(coordinates, {
      radius: radiusInMeters,
      ...RADIUS_CIRCLE_STYLE,
    }).addTo(mapInstance.value as L.Map)
  } else {
    // Actualizar posición y radio del círculo existente
    radiusCircle.value.setLatLng(coordinates)
    radiusCircle.value.setRadius(radiusInMeters)
  }
}

const renderNearbyMarkers = () => {
  if (!mapInstance.value) return

  if (!props.nearbySites || props.nearbySites.length === 0) {
    removeNearbyMarkers()
    hasUserMovedMap.value = false // Resetear cuando no hay sitios
    return
  }

  // Obtener IDs de sitios actuales
  const currentSiteIds = new Set(
    props.nearbySites
      .filter(
        (site) =>
          site.lat != null &&
          site.lon != null &&
          !isNaN(site.lat) &&
          !isNaN(site.lon),
      )
      .map((site) => site.id),
  )

  // Si hay un cambio significativo en los sitios (muchos nuevos o eliminados), resetear el estado
  const existingSiteIds = new Set(markersBySiteId.value.keys())
  const addedSites =
    currentSiteIds.size -
    Array.from(currentSiteIds).filter((id) => existingSiteIds.has(id)).length
  const removedSites =
    existingSiteIds.size -
    Array.from(existingSiteIds).filter((id) => currentSiteIds.has(id)).length

  // Si hay muchos cambios, resetear el estado para permitir ajuste automático
  if (
    addedSites > 3 ||
    removedSites > 3 ||
    (markersBySiteId.value.size === 0 && currentSiteIds.size > 0)
  ) {
    hasUserMovedMap.value = false
  }

  // Eliminar marcadores de sitios que ya no están en la lista
  const markersToRemove: number[] = []
  markersBySiteId.value.forEach((marker, siteId) => {
    if (!currentSiteIds.has(siteId)) {
      marker.remove()
      markersToRemove.push(siteId)
    }
  })
  markersToRemove.forEach((siteId) => {
    markersBySiteId.value.delete(siteId)
  })

  // Crear o actualizar marcadores para cada sitio
  props.nearbySites.forEach((site) => {
    if (
      site.lat != null &&
      site.lon != null &&
      !isNaN(site.lat) &&
      !isNaN(site.lon)
    ) {
      const existingMarker = markersBySiteId.value.get(site.id)
      const coordinates: L.LatLngTuple = [site.lat, site.lon]

      if (existingMarker) {
        // Si el marcador ya existe, solo actualizar su posición si cambió
        const currentPos = existingMarker.getLatLng()
        if (
          Math.abs(currentPos.lat - site.lat) > 0.0001 ||
          Math.abs(currentPos.lng - site.lon) > 0.0001
        ) {
          existingMarker.setLatLng(coordinates)
        }
      } else {
        // Crear nuevo marcador solo si no existe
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
          },
        )

        // Agregar evento de click para navegar al sitio
        marker.on('click', () => {
          router.push({ name: 'sites.show', params: { id: site.id } })
        })

        markersBySiteId.value.set(site.id, marker)
      }
    }
  })

  // Actualizar el array de marcadores para mantener compatibilidad
  nearbyMarkers.value = Array.from(markersBySiteId.value.values())

  // Ajustar la vista solo si el usuario no ha movido el mapa manualmente
  // o si es la primera vez que se renderizan los marcadores
  if (!hasUserMovedMap.value || nearbyMarkers.value.length === 0) {
    nextTick(() => {
      adjustMapBounds()
    })
  }
}

// ============================================================================
// MAP INITIALIZATION & VIEW MANAGEMENT
// ============================================================================

const adjustMapBounds = () => {
  if (!mapInstance.value) return

  const bounds: L.LatLngBounds = L.latLngBounds([])
  let hasBounds = false

  // Agregar el marcador principal si existe
  if (markerInstance.value) {
    bounds.extend(markerInstance.value.getLatLng())
    hasBounds = true
  }

  // Si hay un círculo de radio, incluir sus límites en el ajuste
  if (radiusCircle.value) {
    bounds.extend(radiusCircle.value.getBounds())
    hasBounds = true
  }

  // Agregar todos los marcadores de sitios cercanos
  nearbyMarkers.value.forEach((marker) => {
    bounds.extend(marker.getLatLng())
    hasBounds = true
  })

  // Si hay marcadores, ajustar la vista para mostrarlos todos
  if (hasBounds) {
    // Si solo hay el marcador principal (sin círculo) y no hay sitios cercanos, usar zoom por defecto
    if (
      markerInstance.value &&
      nearbyMarkers.value.length === 0 &&
      !radiusCircle.value
    ) {
      const coordinates: L.LatLngTuple = [Number(props.lat), Number(props.lon)]
      mapInstance.value.setView(coordinates, DEFAULT_ZOOM)
    } else {
      // Si hay múltiples marcadores, círculo de radio, o sitios cercanos, ajustar para mostrarlos todos
      mapInstance.value.fitBounds(bounds, { padding: [50, 50], maxZoom: 15 })
    }
  } else if (props.interactive && !hasCoordinates.value) {
    // Si no hay marcadores y es interactivo sin coordenadas, mostrar vista por defecto
    const defaultCoordinates: L.LatLngTuple = [DEFAULT_LAT, DEFAULT_LON]
    mapInstance.value.setView(defaultCoordinates, DEFAULT_ZOOM)
  } else if (
    !hasCoordinates.value &&
    nearbyMarkers.value.length === 0 &&
    props.nearbySites &&
    props.nearbySites.length > 0
  ) {
    // Si hay sitios cercanos pero aún no se han renderizado los marcadores, esperar un momento
    // Esto se manejará en renderNearbyMarkers
  }
}

const initializeMap = () => {
  if (!mapContainerRef.value) return

  // Si es interactivo, siempre mostrar el mapa (incluso sin coordenadas)
  // Si no es interactivo, mostrar si hay coordenadas o si hay sitios cercanos
  if (
    !props.interactive &&
    !hasCoordinates.value &&
    (!props.nearbySites || props.nearbySites.length === 0)
  )
    return

  if (!mapInstance.value) {
    // Resetear el estado cuando se inicializa el mapa
    hasUserMovedMap.value = false

    mapInstance.value = L.map(mapContainerRef.value, {
      zoomControl: true,
      scrollWheelZoom: props.interactive,
      attributionControl: true,
    })

    // Detectar cuando el usuario mueve el mapa manualmente
    mapInstance.value.on('dragstart', () => {
      hasUserMovedMap.value = true
    })
    mapInstance.value.on('zoomstart', () => {
      hasUserMovedMap.value = true
    })

    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
      attribution:
        '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>',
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
            }
          })
        }
        emit('location-change', { lat: e.latlng.lat, lon: e.latlng.lng })
      })
    }
  }

  mapInstance.value.invalidateSize()
  renderMarker()
  renderRadiusCircle()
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

const scheduleMapUpdate = () => {
  nextTick(() => {
    initializeMap()
  })
}

// ============================================================================
// PUBLIC API (EXPOSED METHODS)
// ============================================================================

const resetToDefaultZoom = () => {
  if (!mapInstance.value) return

  // Cuando se busca, siempre hacer zoom 14
  if (hasCoordinates.value) {
    // Si hay coordenadas, hacer zoom 14 en esa ubicación
    const coordinates: L.LatLngTuple = [Number(props.lat), Number(props.lon)]
    mapInstance.value.setView(coordinates, DEFAULT_ZOOM)
  } else {
    // Si no hay coordenadas, volver a La Plata con zoom 14
    const defaultCoordinates: L.LatLngTuple = [DEFAULT_LAT, DEFAULT_LON]
    mapInstance.value.setView(defaultCoordinates, DEFAULT_ZOOM)
  }

  // Resetear el flag para permitir ajustes automáticos futuros
  hasUserMovedMap.value = false
}

defineExpose({
  resetToDefaultZoom,
})

// ============================================================================
// LIFECYCLE HOOKS
// ============================================================================

onMounted(() => {
  // Si es interactivo, siempre inicializar el mapa
  // Si no es interactivo, inicializar si hay coordenadas o sitios cercanos
  if (
    props.interactive ||
    hasCoordinates.value ||
    (props.nearbySites && props.nearbySites.length > 0)
  ) {
    scheduleMapUpdate()
  }
  window.addEventListener('resize', scheduleMapUpdate)
})

onBeforeUnmount(() => {
  window.removeEventListener('resize', scheduleMapUpdate)
  teardownMap()
})

// ============================================================================
// WATCHERS
// ============================================================================

watch(
  () => [props.lat, props.lon],
  () => {
    // Si no es interactivo y no hay coordenadas ni sitios cercanos, destruir el mapa
    if (
      !props.interactive &&
      !hasCoordinates.value &&
      (!props.nearbySites || props.nearbySites.length === 0)
    ) {
      teardownMap()
      return
    }
    // Si es interactivo o hay sitios cercanos, actualizar el mapa
    scheduleMapUpdate()
  },
)

watch(
  () => props.radius,
  () => {
    if (mapInstance.value) {
      renderRadiusCircle()
    }
  },
)

watch(
  () => nearbySitesKey.value,
  () => {
    if (mapInstance.value) {
      renderNearbyMarkers()
    }
  },
)
</script>

<template>
  <section class="mb-8" aria-labelledby="site-map-title">
    <Text v-if="!interactive" variant="h2" as="h3" class="mb-3">Ubicación</Text>

    <template
      v-if="
        interactive || hasCoordinates || (nearbySites && nearbySites.length > 0)
      "
    >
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
            Haz clic en el mapa para mover el marcador. También puedes
            arrastrarlo.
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
      <Text variant="muted"
        >Aún no hay coordenadas disponibles para este sitio.</Text
      >
    </div>
  </section>
</template>

<style scoped>
.leaflet-container {
  width: 100%;
  height: 100%;
}
</style>
