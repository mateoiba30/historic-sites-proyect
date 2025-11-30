<template>
  <div class="flex flex-col gap-6 mb-8 sites-filters">
    <!-- Buscador -->
    <div class="flex items-end gap-3 w-full">
      <div class="flex-1 min-w-[200px]">
        <Text variant="muted-sm" class="block mb-2">Buscar</Text>
        <Input
          v-model="filters.formValues.value.search"
          @keyup.enter="filters.applyFilters()"
          placeholder="Nombre, descripción..."
        />
      </div>

      <Button @click="filters.applyFilters()" variant="default" size="default">
        Buscar
      </Button>
    </div>

    <!-- Selectores -->
    <div class="flex flex-wrap items-end gap-4">
      <!-- Provincia -->
      <div class="min-w-[180px] flex-1">
        <Text variant="muted-sm" class="block mb-2">Provincia</Text>
        <select
          v-model="filters.formValues.value.province"
          class="flex h-9 w-full rounded-md border border-input bg-transparent px-3 py-1 text-sm shadow-xs transition-[color,box-shadow] outline-none focus-visible:border-ring focus-visible:ring-ring/50 focus-visible:ring-[3px] disabled:cursor-not-allowed disabled:opacity-50"
        >
          <option :value="null">Todas</option>
          <option v-for="prov in provinces" :key="prov.id" :value="prov.id">
            {{ prov.name }}
          </option>
        </select>
      </div>

      <!-- Ciudad -->
      <div class="min-w-[180px] flex-1">
        <Text variant="muted-sm" class="block mb-2">Ciudad</Text>
        <Input
          v-model="filters.formValues.value.city"
          @keyup.enter="filters.applyFilters()"
          placeholder="Ej: CABA, Córdoba..."
        />
      </div>

      <!-- Tags -->
      <div class="min-w-[180px] flex-1">
        <Text variant="muted-sm" class="block mb-2">Tags</Text>
        <select
          v-model="filters.formValues.value.tags"
          class="flex h-9 w-full rounded-md border border-input bg-transparent px-3 py-1 text-sm shadow-xs transition-[color,box-shadow] outline-none focus-visible:border-ring focus-visible:ring-ring/50 focus-visible:ring-[3px] disabled:cursor-not-allowed disabled:opacity-50"
        >
          <option :value="null">Todos</option>
          <option v-for="tag in tags" :key="tag.id" :value="tag.id">
            {{ tag.name }}
          </option>
        </select>
      </div>

      <!-- Favoritos -->
      <div class="flex flex-col gap-1 min-w-[150px]">
        <div class="flex items-center gap-2 h-9">
          <input
            type="checkbox"
            v-model="filters.formValues.value.favorites"
            :disabled="!authStore.isAuthenticated"
            class="h-4 w-4 rounded border-input disabled:opacity-50 disabled:cursor-not-allowed"
          />
          <Text
            variant="muted-sm"
            :class="
              authStore.isAuthenticated ? '' : 'opacity-50 cursor-not-allowed'
            "
          >
            Solo favoritos
          </Text>
        </div>
        <Text
          v-if="!authStore.isAuthenticated"
          variant="muted-sm"
          class="text-xs italic"
        >
          Inicia sesión para usar esta función
        </Text>
      </div>

      <!-- Orden -->
      <div class="min-w-[180px] flex-1">
        <Text variant="muted-sm" class="block mb-2">Ordenar por</Text>
        <select
          v-model="filters.formValues.value.orderBy"
          class="flex h-9 w-full rounded-md border border-input bg-transparent px-3 py-1 text-sm shadow-xs transition-[color,box-shadow] outline-none focus-visible:border-ring focus-visible:ring-ring/50 focus-visible:ring-[3px] disabled:cursor-not-allowed disabled:opacity-50"
        >
          <option value="latest">Más recientes</option>
          <option value="oldest">Más antiguos</option>
          <option value="most_viewed">Más vistos</option>
          <option value="rating-5-1">Mejor valorados</option>
          <option value="rating-1-5">Peor valorados</option>
          <option value="name_asc">Nombre A-Z</option>
          <option value="name_desc">Nombre Z-A</option>
        </select>
      </div>

      <!-- Limpiar -->
      <Button
        type="button"
        variant="outline"
        size="default"
        @click="
          () => {
            filters.resetFilters()
            filters.applyFilters()
          }
        "
        :disabled="!filters.hasActiveFilters.value"
      >
        Limpiar
      </Button>
    </div>

    <!-- Aviso -->
    <div
      v-if="filters.hasUnappliedChanges.value"
      class="px-4 py-3 rounded-md bg-yellow-50 dark:bg-yellow-900/20 border border-yellow-200 dark:border-yellow-800"
    >
      <Text variant="muted-sm" class="text-yellow-800 dark:text-yellow-200">
        Tienes cambios sin aplicar
      </Text>
    </div>

    <!-- MAPA INTERACTIVO COLAPSABLE -->
    <div class="w-full border border-border rounded-md overflow-hidden">
      <!-- Barra colapsable -->
      <button
        @click="isMapExpanded = !isMapExpanded"
        class="w-full px-4 py-3 flex items-center justify-between bg-muted/30 hover:bg-muted/50 transition-colors"
      >
        <Text variant="p" class="font-medium">Mapa de ubicación</Text>
        <ChevronDown
          v-if="!isMapExpanded"
          class="w-5 h-5 text-muted-foreground"
        />
        <ChevronUp v-else class="w-5 h-5 text-muted-foreground" />
      </button>

      <!-- Contenido del mapa -->
      <div v-if="isMapExpanded" class="p-4 space-y-3">
        <div
          class="px-2 py-2 rounded-md bg-blue-50 dark:bg-blue-900/20 border border-blue-200 dark:border-blue-800"
        >
          <Text variant="muted-sm" class="text-blue-800 dark:text-blue-200">
            <template v-if="selectedLat !== null && selectedLon !== null">
              Selecciona una ubicación en el mapa y ajusta el radio de búsqueda.
              El radio por defecto es <strong>10 km</strong>.
            </template>
            <template v-else>
              Haz clic en el mapa para seleccionar una ubicación. Se aplicará un
              radio de búsqueda por defecto de <strong>10 km</strong>.
            </template>
          </Text>
        </div>

        <!-- Control de radio -->
        <div
          v-if="selectedLat !== null && selectedLon !== null"
          class="flex items-end gap-3"
        >
          <div class="flex-1 min-w-[150px]">
            <Text variant="muted-sm" class="block mb-2"
              >Radio de búsqueda (km)</Text
            >
            <Input
              v-model.number="selectedRadius"
              type="number"
              min="1"
              max="100"
              step="1"
              placeholder="10"
              :class="
                radiusError ? 'border-red-500 focus-visible:border-red-500' : ''
              "
              @keyup.enter="handleRadiusEnter"
              @blur="validateRadius"
            />
            <Text
              v-if="radiusError"
              variant="muted-sm"
              class="text-red-500 mt-1"
            >
              {{ radiusError }}
            </Text>
          </div>
          <Button
            @click="filters.applyFilters()"
            variant="default"
            size="default"
            :disabled="!filters.hasUnappliedChanges.value || !!radiusError"
          >
            Aplicar radio
          </Button>
        </div>

        <SiteMap
          ref="mapRef"
          :lat="selectedLat"
          :lon="selectedLon"
          name="Ubicación"
          short-description="Haz clic en el mapa para seleccionar una ubicación"
          :interactive="true"
          :nearby-sites="sitesWithCoordinates"
          :radius="filters.formValues.value.radius"
          @location-change="handleLocationChange"
        />
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { Site } from '@/api/_generated'

import { computed, nextTick, ref, watch } from 'vue'

import { ChevronDown, ChevronUp } from 'lucide-vue-next'

import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'

import { useGetAllProvincesQuery } from '@/api/provinces/queries'
import { useGetAllTagsQuery } from '@/api/tags/queries'
import SiteMap from '@/components/sites/SiteMap.vue'
import Text from '@/components/Text.vue'
import { useSitesFilters } from '@/composables/useSitesFilters'
import { useAuthStore } from '@/stores'

const props = defineProps<{
  sites?: Site[]
}>()

const filters = useSitesFilters()
const authStore = useAuthStore()

const { data: provincesData } = useGetAllProvincesQuery()
const { data: tagsData } = useGetAllTagsQuery({ page: 1, perPage: 100 })

const provinces = computed(() => provincesData.value?.data || [])
const tags = computed(() => tagsData.value?.data || [])

// Guardar los filtros aplicados anteriores para detectar cambios reales
const previousAppliedFilters = ref<string>('')
// Flag para indicar que necesitamos actualizar los sitios del mapa cuando cambien props.sites
const needsMapUpdate = ref(false)
// Sitios para mostrar en el mapa - solo se actualizan cuando cambian los filtros aplicados
const mapSites = ref<Site[]>([])

// Filtrar sitios que tienen coordenadas válidas para mostrar en el mapa
const sitesWithCoordinates = computed(() => {
  return mapSites.value.filter(
    (site) =>
      site.lat != null &&
      site.lon != null &&
      !isNaN(site.lat) &&
      !isNaN(site.lon),
  )
})

// MAPA COLAPSABLE - expandido por defecto
const isMapExpanded = ref(true)
const DEFAULT_RADIUS = 10
const MAX_RADIUS = 100
const mapRef = ref<InstanceType<typeof SiteMap> | null>(null)
const radiusError = ref<string | null>(null)

// Sincronizar coordenadas del mapa con los filtros
// Si no hay coordenadas seleccionadas, usar null para que el mapa no muestre marcador
const selectedLat = computed({
  get: () => filters.formValues.value.lat ?? null,
  set: (value) => filters.updateField('lat', value),
})

const selectedLon = computed({
  get: () => filters.formValues.value.lon ?? null,
  set: (value) => filters.updateField('lon', value),
})

const selectedRadius = computed({
  get: () => filters.formValues.value.radius ?? DEFAULT_RADIUS,
  set: (value: number | string | null | undefined) => {
    if (value === null || value === undefined || value === '') {
      // Permitir campo vacío temporalmente
      radiusError.value = null
      return
    }

    const numValue =
      typeof value === 'number' ? value : parseFloat(String(value))
    if (!isNaN(numValue) && numValue > 0) {
      // Validar que no exceda el máximo
      if (numValue > MAX_RADIUS) {
        radiusError.value = `El radio máximo permitido es ${MAX_RADIUS} km`
        filters.updateField('radius', MAX_RADIUS)
      } else if (numValue < 1) {
        radiusError.value = 'El radio mínimo es 1 km'
        filters.updateField('radius', 1)
      } else {
        radiusError.value = null
        filters.updateField('radius', numValue)
      }
    }
  },
})

const validateRadius = () => {
  const radius = filters.formValues.value.radius
  if (radius === null || radius === undefined) {
    radiusError.value = null
    return
  }

  if (radius > MAX_RADIUS) {
    radiusError.value = `El radio máximo permitido es ${MAX_RADIUS} km`
    filters.updateField('radius', MAX_RADIUS)
  } else if (radius < 1) {
    radiusError.value = 'El radio mínimo es 1 km'
    filters.updateField('radius', 1)
  } else {
    radiusError.value = null
  }
}

const handleRadiusEnter = () => {
  validateRadius()
  if (!radiusError.value) {
    filters.applyFilters()
  }
}

const handleLocationChange = (location: { lat: number; lon: number }) => {
  filters.updateField('lat', location.lat)
  filters.updateField('lon', location.lon)
  // Aplicar radio por defecto de 10 si no está establecido
  if (filters.formValues.value.radius === null) {
    filters.updateField('radius', DEFAULT_RADIUS)
  }
}

// Watch para detectar cuando se aplican filtros (cambios reales en appliedFilters)
watch(
  () => filters.appliedFilters.value,
  (newFilters) => {
    // Crear una clave única basada en los filtros (sin incluir paginación)
    const filtersKey = JSON.stringify({
      search: newFilters.search,
      city: newFilters.city,
      province: newFilters.province,
      tags: newFilters.tags,
      favorites: newFilters.favorites,
      orderBy: newFilters.orderBy,
      lat: newFilters.lat,
      lon: newFilters.lon,
      radius: newFilters.radius,
    })

    // Solo actualizar si los filtros realmente cambiaron
    if (filtersKey !== previousAppliedFilters.value) {
      previousAppliedFilters.value = filtersKey
      // Marcar que necesitamos actualizar cuando props.sites cambie
      needsMapUpdate.value = true

      // Hacer zoom por defecto cuando se aplican filtros
      if (mapRef.value) {
        nextTick(() => {
          mapRef.value?.resetToDefaultZoom()
        })
      }
    }
  },
  { deep: true, immediate: true },
)

// Watch para actualizar los sitios del mapa cuando cambian props.sites
// Esto se ejecuta después de que la query se completa con los nuevos datos
// Ahora se actualiza siempre que cambien los sitios (incluyendo cambios de página)
watch(
  () => props.sites,
  (newSites) => {
    // Actualizar siempre que cambien los sitios (filtros o paginación)
    mapSites.value = [...(newSites || [])]
    needsMapUpdate.value = false
  },
  { immediate: true },
)

// Desmarcar favoritos automáticamente cuando el usuario cierra sesión
watch(
  () => authStore.isAuthenticated,
  (isAuthenticated) => {
    if (!isAuthenticated && filters.formValues.value.favorites) {
      filters.formValues.value.favorites = false
      filters.applyFilters()
    }
  },
)
</script>
