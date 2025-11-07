<script setup lang="ts">
import { reactive } from 'vue'

// 1️⃣ Definimos los filtros y su estado reactivo
const filters = reactive({
  search: '',           // búsqueda por texto (nombre o descripción)
  city: '',             // ciudad seleccionada
  province: '',         // provincia seleccionada
  tags: '', // tags seleccionados (multi)
  favorites: false      // si solo se muestran favoritos
})

// 2️⃣ Declaramos qué eventos emitirá el componente al padre
const emit = defineEmits<{
  (e: 'filterChange', filters: any): void
}>()

// 3️⃣ Listas de ejemplo para selects
const provinces = ['Buenos Aires', 'Córdoba', 'Tucumán', 'Santa Fe']
const cities = ['Buenos Aires', 'Córdoba', 'Alta Gracia', 'Mar del Plata']
const tags = ['Museo', 'Catedral', 'Estancia', 'Casa Histórica']

// 4️⃣ Función que emite los filtros actuales cada vez que cambian
function onFilterChange() {
  emit('filterChange', { ...filters })
}

// 5️⃣ Función para resetear todos los filtros
function resetFilters() {
  filters.search = ''
  filters.city = ''
  filters.province = ''
  filters.tags = ''
  filters.favorites = false
  onFilterChange() // notificar al padre del reset
}
</script>

<template>
  <div class="flex flex-wrap gap-4 mb-6 items-end">

    <!-- Select de provincia -->
    <div class="min-w-[120px]">
      <label>Provincia</label>
      <select v-model="filters.province" @change="onFilterChange" class="border border-gray-300 rounded px-2 py-1 w-full text-gray-500">
        <option value="">Todas</option>
        <option v-for="prov in provinces" :key="prov">{{ prov }}</option>
      </select>
    </div>

    <!-- Select de ciudad -->
    <div class="min-w-[120px]">
      <label>Ciudad</label>
      <select v-model="filters.city" @change="onFilterChange" class="border border-gray-300 rounded px-2 py-1 w-full text-gray-500">
        <option value="">Todas</option>
        <option v-for="city in cities" :key="city">{{ city }}</option>
      </select>
    </div>

    <!-- Select de tags múltiple -->
    <div class="min-w-[120px]">
      <label>Tags</label>
      <select v-model="filters.tags" @change="onFilterChange" class="border border-gray-300 rounded px-2 py-1 w-full text-gray-500">
        <option value="">Todas</option>
        <option v-for="tag in tags" :key="tag">{{tag}}</option>
      </select>
    </div>

    <!-- Botón de reset -->
    <div>
      <button @click="resetFilters" class="h-8 text-lg w-full border-2 border-primary/50 rounded px-3 py- bg-white/90 text-gray-900 focus:bg-white focus:outline-none transition-colors">Limpiar</button>
    </div>
  </div>
</template>
