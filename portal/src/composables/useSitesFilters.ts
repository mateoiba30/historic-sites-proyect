import { ref, computed } from 'vue'
import { useQueryParams, queryParsers } from '@/composables/useQueryParams'
import type { ApiSitesApiGetAllSitesRequest } from '@/api/_generated'

export interface SitesFiltersForm {
  search: string
  city: string
  province: number | null
  tags: number | null    // <-- single tag id o null
  favorites: boolean
  orderBy: string        // <- ahora es string para que coincida con backend
}

const defaultFilters: SitesFiltersForm = {
  search: '',
  city: '',
  province: null,
  tags: null,
  favorites: false,
  orderBy: 'latest'      // <- string que entiende backend
}

// Schema para query params
const filtersSchema = {
  search: queryParsers.string(),
  city: queryParsers.string(),
  province: queryParsers.number(),
  tags: queryParsers.number(),
  favorites: queryParsers.boolean(),
  orderBy: queryParsers.string()
}

export function useSitesFilters() {
  const queryParams = useQueryParams(filtersSchema, defaultFilters, {
    autoSync: false,
    replaceHistory: false
  })

  const formValues = ref<SitesFiltersForm>({ ...queryParams.state.value } as SitesFiltersForm)
  const appliedFilters = computed(() => queryParams.state.value as SitesFiltersForm)

  const hasUnappliedChanges = computed(() => {
    return JSON.stringify(formValues.value) !== JSON.stringify(appliedFilters.value)
  })

  const hasActiveFilters = computed(() => {
    return JSON.stringify(appliedFilters.value) !== JSON.stringify(defaultFilters)
  })

  const apiParams = computed<ApiSitesApiGetAllSitesRequest>(() => {
    const filters = appliedFilters.value
    return {
      search: filters.search || undefined,
      city: filters.city || undefined,
      province: filters.province ?? undefined,
      tags: filters.tags !== null && filters.tags !== undefined ? [filters.tags] : undefined,
      favorites: filters.favorites ? true : undefined,
      orderBy: filters.orderBy,
      page: 1,
      perPage: 24
    } as ApiSitesApiGetAllSitesRequest
  })

  function applyFilters() {
    queryParams.set(formValues.value)
    queryParams.syncToUrl()
  }

  function resetFilters() {
    formValues.value = { ...defaultFilters }
    queryParams.reset()
  }

  function cancelChanges() {
    formValues.value = { ...appliedFilters.value }
  }

  function updateField<K extends keyof SitesFiltersForm>(
    field: K,
    value: SitesFiltersForm[K]
  ) {
    formValues.value[field] = value
  }

  return {
    formValues,
    appliedFilters,
    apiParams,
    hasUnappliedChanges,
    hasActiveFilters,
    applyFilters,
    resetFilters,
    cancelChanges,
    updateField
  }
}

