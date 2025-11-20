<template>
  <div class="flex flex-col gap-4 mb-6 sites-filters">

    <!-- Buscador -->
    <div class="flex items-end gap-3 w-full">
      <div class="flex-1 min-w-[200px]">
        <label class="block mb-1 text-sm">Buscar</label>
        <input
          v-model="filters.formValues.value.search"
          @keyup.enter="filters.applyFilters()"
          placeholder="Nombre, descripción..."
          class="border border-gray-300 rounded px-2 py-1 w-full text-gray-500 bg-transparent"
        />
      </div>

      <div class="flex items-end">
        <button
          @click="filters.applyFilters()"
          class="h-8 px-3 border border-primary/50 rounded bg-white text-gray-900 hover:bg-gray-50 transition"
        >
          Buscar
        </button>
      </div>
    </div>

    <!-- Selectores -->
    <div class="flex flex-wrap items-end gap-4">

      <!-- Provincia -->
      <div class="min-w-[180px] flex-1">
        <label class="block mb-1 text-sm">Provincia</label>
        <select
          v-model="filters.formValues.value.province"
          class="border border-gray-300 rounded px-3 py-2 w-full text-gray-500 bg-transparent"
        >
          <option :value="null">Todas</option>
          <option v-for="prov in provinces" :key="prov.id" :value="prov.id">{{ prov.name }}</option>
        </select>
      </div>

      <!-- Ciudad -->
      <div class="min-w-[180px] flex-1">
        <label class="block mb-1 text-sm">Ciudad</label>
        <input
          v-model="filters.formValues.value.city"
          @keyup.enter="filters.applyFilters()"
          placeholder="Ej: CABA, Córdoba..."
          class="border border-gray-300 rounded px-3 py-2 w-full text-gray-500 bg-transparent"
        />
      </div>

      <!-- Tags -->
      <div class="min-w-[180px] flex-1">
        <label class="block mb-1 text-sm">Tags</label>
        <select
          v-model="filters.formValues.value.tags"
          class="border border-gray-300 rounded px-3 py-2 w-full text-gray-500 bg-transparent"
        >
          <option :value="null">Todos</option>
          <option v-for="tag in tags" :key="tag.id" :value="tag.id">{{ tag.name }}</option>
        </select>
      </div>

      <!-- Favoritos -->
      <div class="flex flex-col gap-1 min-w-[150px]">
        <div class="flex items-center gap-2">
          <input
            type="checkbox"
            v-model="filters.formValues.value.favorites"
            :disabled="!authStore.isAuthenticated"
            class="h-4 w-4 disabled:opacity-50 disabled:cursor-not-allowed"
          />
          <label
            class="text-sm"
            :class="{ 'opacity-50 cursor-not-allowed': !authStore.isAuthenticated }"
          >
            Solo favoritos
          </label>
        </div>
        <span v-if="!authStore.isAuthenticated" class="text-xs text-gray-500 italic">
          Inicia sesión para usar esta función
        </span>
      </div>

      <!-- Orden -->
      <div class="min-w-[180px] flex-1">
        <label class="block mb-1 text-sm">Ordenar por</label>
        <select
          v-model="filters.formValues.value.orderBy"
          class="border border-gray-300 rounded px-3 py-2 w-full text-gray-500 bg-transparent"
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
      <div class="flex items-end">
        <button
          type="button"
          @click="() => { filters.resetFilters(); filters.applyFilters(); }"
          :disabled="!filters.hasActiveFilters.value"
          class="h-8 px-3 border border-primary/50 rounded bg-white text-gray-900 disabled:opacity-50"
        >
          Limpiar
        </button>
      </div>
    </div>

    <!-- Aviso -->
    <div
      v-if="filters.hasUnappliedChanges.value"
      class="px-3 py-2 mt-1 rounded bg-yellow-50 text-yellow-700 text-sm border border-yellow-200"
    >
      Tienes cambios sin aplicar
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, watch } from 'vue'
import { useSitesFilters } from '@/composables/useSitesFilters'
import { useGetAllProvincesQuery } from '@/api/provinces/queries'
import { useGetAllTagsQuery } from '@/api/tags/queries'
import { useAuthStore } from '@/stores'

const filters = useSitesFilters()
const authStore = useAuthStore()

const { data: provincesData } = useGetAllProvincesQuery()
const { data: tagsData } = useGetAllTagsQuery({ page: 1, perPage: 100 })

const provinces = computed(() => provincesData.value?.data || [])
const tags = computed(() => tagsData.value?.data || [])

// Desmarcar favoritos automáticamente cuando el usuario cierra sesión
watch(
  () => authStore.isAuthenticated,
  (isAuthenticated) => {
    if (!isAuthenticated && filters.formValues.value.favorites) {
      filters.formValues.value.favorites = false
      filters.applyFilters()
    }
  }
)
</script>







