<template>
  <div class="w-full">
    <div class="flex justify-center w-full">
      <div class="flex flex-col items-center space-y-4 w-full max-w-6xl mt-4 px-4">
        
        <!-- FILTROS -->
        <SitesFilters />

        <!-- GRID + PAGINACIÓN (componente separado) -->
        <SitesGrid
          :sites="sitesQuery"
          :page="currentPage"
          :totalPages="totalPages"
          :onNextPage="() => goToPage(currentPage + 1)"
          :onPrevPage="() => goToPage(currentPage - 1)"
        />
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import { useSitesFilters } from '@/composables/useSitesFilters'
import { useGetAllSitesQuery } from '@/api/sites/queries'

import SitesFilters from '@/components/sites/SitesFilters.vue'
import SitesGrid from '@/components/sites/SitesGrid.vue'

// FILTROS
const filters = useSitesFilters()

// PAGINACIÓN
const currentPage = ref(1)
const perPage = 24

// PARAMS PARA API
const queryParamsWithPagination = computed(() => ({
  ...(filters.apiParams?.value ?? {}),
  page: currentPage.value,
  perPage
}))

// QUERY: PASAMOS EL COMPUTED DIRECTAMENTE
const sitesQuery = useGetAllSitesQuery(queryParamsWithPagination)

// TOTAL ITEMS
const totalItems = computed(() => {
  const r = sitesQuery.data as any
  if (!r) return 0
  if (r.meta?.total !== undefined) return Number(r.meta.total)
  if (r.total !== undefined) return Number(r.total)
  if (Array.isArray(r.data)) return r.data.length
  return 0
})

// PER PAGE (de backend o fallback)
const perPageValue = computed(() => {
  const r = sitesQuery.data as any
  return r?.meta?.perPage ?? r?.perPage ?? perPage
})

// TOTAL PAGES
const totalPages = computed(() => {
  const tp = perPageValue.value
  return tp > 0 ? Math.max(1, Math.ceil(totalItems.value / tp)) : 1
})

// NAVEGAR ENTRE PÁGINAS
function goToPage(page: number) {
  const p = Math.max(1, Math.min(page, totalPages.value))
  if (p === currentPage.value) return
  currentPage.value = p
  try { sitesQuery.refetch?.() } catch {}
  window.scrollTo({ top: 0, behavior: 'smooth' })
}
</script>

