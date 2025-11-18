<template>
  <div class="flex flex-col gap-4 mb-6 sites-filters">

    <!-- Línea 1: Buscador -->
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

    <!-- Línea 2: Selectores -->
    <div class="flex flex-wrap items-end gap-4">

      <!-- Provincia -->
      <div class="min-w-[180px] flex-1">
        <label class="block mb-1 text-sm">Provincia</label>
        <select
          v-model="filters.formValues.value.province"
          class="border border-gray-300 rounded px-3 py-2 w-full text-gray-500 bg-transparent"
        >
          <option :value="null">Todas</option>
          <option
            v-for="prov in provinces"
            :key="prov.id"
            :value="prov.id"
          >
            {{ prov.name }}
          </option>
        </select>
      </div>

      <!-- Ciudad (misma apariencia y tamaño que Provincia) -->
      <div class="min-w-[180px] flex-1">
        <label class="block mb-1 text-sm">Ciudad</label>
        <input
          v-model="filters.formValues.value.city"
          placeholder="Ej: CABA, Córdoba..."
          class="border border-gray-300 rounded px-3 py-2 w-full text-gray-500 bg-transparent"
        />
      </div>

      <!-- Tags (mismo estilo que provincia) -->
      <div class="min-w-[180px] flex-1">
        <label class="block mb-1 text-sm">Tags</label>
        <select
          v-model="filters.formValues.value.tags"
          class="border border-gray-300 rounded px-3 py-2 w-full text-gray-500 bg-transparent"
        >
          <option :value="null">Todos</option>
          <option
            v-for="tag in tags"
            :key="tag.id"
            :value="tag.id"
          >
            {{ tag.name }}
          </option>
        </select>
      </div>

      <!-- Favoritos -->
      <div class="flex items-center gap-2 min-w-[150px]">
        <input
          type="checkbox"
          v-model="filters.formValues.value.favorites"
          class="h-4 w-4"
        />
        <label class="text-sm">Solo favoritos</label>
      </div>

      <!-- Orden -->
      <div class="min-w-[180px] flex-1">
        <label class="block mb-1 text-sm">Ordenar por</label>
        <select
          v-model="filters.formValues.value.orderBy"
          class="border border-gray-300 rounded px-3 py-2 w-full text-gray-500 bg-transparent"
        >
          <option :value="GetAllSitesOrderByEnum.CreatedAtDesc">Más recientes</option>
          <option :value="GetAllSitesOrderByEnum.CreatedAtAsc">Más antiguos</option>
          <option :value="GetAllSitesOrderByEnum.NameAsc">Nombre (A-Z)</option>
          <option :value="GetAllSitesOrderByEnum.NameDesc">Nombre (Z-A)</option>
          <option :value="GetAllSitesOrderByEnum.RankingDesc">Mejor valorados</option>
          <option :value="GetAllSitesOrderByEnum.RankingAsc">Peor valorados</option>
        </select>
      </div>

      <!-- Botón Limpiar -->
      <div class="flex items-end">
        <button
          type="button"
          @click="filters.resetFilters()"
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
import { computed } from 'vue'
import { useSitesFilters } from '@/composables/useSitesFilters'
import { useGetAllProvincesQuery } from '@/api/provinces/queries'
import { useGetAllTagsQuery } from '@/api/tags/queries'
import { GetAllSitesOrderByEnum } from '@/api/_generated'

const filters = useSitesFilters()

// Provincias y tags desde API
const { data: provincesData } = useGetAllProvincesQuery()
const { data: tagsData } = useGetAllTagsQuery({ page: 1, perPage: 100 })

const provinces = computed(() => provincesData.value?.data || [])
const tags = computed(() => tagsData.value?.data || [])
</script>



