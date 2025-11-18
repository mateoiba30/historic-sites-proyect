<script setup lang="ts">
import type { ApiSitesApiGetAllSitesRequest } from '@/api/_generated';
import { reactive } from 'vue'


// Definimos los filtros y su estado reactivo
const filters:Omit<ApiSitesApiGetAllSitesRequest, "page" | "per_page" | "lat" | "lon" | "radius"> = reactive({
  search: '',           // búsqueda por texto (nombre o descripción)
  city: '',             // ciudad seleccionada
  province: int,         // provincia seleccionada
  tags: '', // tags seleccionados (multi)
  favorites: false      // si solo se muestran favoritos
})

// Declaramos qué eventos emitirá el componente al padre
const emit = defineEmits<{
  (e: 'search', filters: any): void
}>()

// Listas de ejemplo para selects
const provinces = ['Buenos Aires', 'Córdoba', 'Tucumán', 'Santa Fe']
const cities = ['Buenos Aires', 'Córdoba', 'Alta Gracia', 'Mar del Plata']
const tags = ['Museo', 'Catedral', 'Estancia', 'Casa Histórica']

function onSearch() {
  // Emite una copia plana de los filtros para evitar referencias reactivas compartidas
  emit('search', {
    ...filters
  })
}

// Función para resetear todos los filtros
function resetFilters() {
  filters.search = ''
  filters.city = ''
  filters.province = ''
  filters.tags = ''
  filters.favorites = false
  onSearch() // notificar al padre del reset
}
</script>

<template>
  <div class="flex flex-col gap-4 mb-6">

    <div class="flex items-end gap-3 w-full">
      <div class="flex-1 min-w-[200px]">
        <label>Buscar</label>
        <input
          v-model="filters.search"
          @keyup.enter="onSearch"
          placeholder="Nombre, descripción..."
          class="border border-gray-300 rounded px-2 py-1 w-full text-gray-500"
        />
      </div>

      <div class="flex items-end">
        <button
          @click="onSearch"
          class="h-8 px-3 border border-primary/50 rounded bg-white text-gray-900">
          Buscar
        </button>
      </div>
    </div>

    <div class="flex flex-wrap items-end gap-4">
      <div class="min-w-[180px]">
        <label class="block mb-1">Provincia</label>
        <select v-model="filters.province" class="border border-gray-300 rounded px-3 py-2 w-full text-gray-500 bg-transparent">
          <option value="">Todas</option>
          <option v-for="prov in provinces" :key="prov" :value="prov">{{ prov }}</option>
        </select>
      </div>

      <div class="min-w-[180px]">
        <label class="block mb-1">Ciudad</label>
        <select v-model="filters.city" class="border border-gray-300 rounded px-3 py-2 w-full text-gray-500 bg-transparent">
          <option value="">Todas</option>
          <option v-for="c in cities" :key="c" :value="c">{{ c }}</option>
        </select>
      </div>

      <div class="min-w-[180px]">
        <label class="block mb-1">Tags</label>
        <select v-model="filters.tags" class="border border-gray-300 rounded px-3 py-2 w-full text-gray-500 bg-transparent">
          <option value="">Todas</option>
          <option v-for="t in tags" :key="t" :value="t">{{ t }}</option>
        </select>
      </div>

      <div class="flex items-end">
        <button
          type="button"
          @click="resetFilters"
          class="h-8 px-3 border border-primary/50 rounded bg-white text-gray-900">
          Limpiar
        </button>
      </div>
    </div>
  </div>
</template>

