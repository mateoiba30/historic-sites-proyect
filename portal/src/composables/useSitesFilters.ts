import type {
  ApiSitesApiGetAllSitesRequest,
  GetAllSitesOrderByEnum,
} from '@/api/_generated'

import { computed, ref } from 'vue'

import { queryParsers, useQueryParams } from '@/composables/useQueryParams'

export interface SitesFiltersForm {
  search: string
  city: string
  province: number | null
  tags: number | null
  favorites: boolean
  orderBy: string
  lat: number | null
  lon: number | null
  radius: number | null
}

const defaultFilters: SitesFiltersForm = {
  search: '',
  city: '',
  province: null,
  tags: null,
  favorites: false,
  orderBy: 'latest',
  lat: null,
  lon: null,
  radius: null,
}

// Schema URL
const filtersSchema = {
  search: queryParsers.string(),
  city: queryParsers.string(),
  province: queryParsers.number(),
  tags: queryParsers.number(),
  favorites: queryParsers.boolean(),
  orderBy: queryParsers.string(),
  lat: queryParsers.float(),
  lon: queryParsers.float(),
  radius: queryParsers.float(),
}

export function useSitesFilters() {
  const queryParams = useQueryParams(filtersSchema, defaultFilters, {
    autoSync: false,
    replaceHistory: false,
  })

  const formValues = ref<SitesFiltersForm>({ ...queryParams.state.value })
  const appliedFilters = computed(
    () => queryParams.state.value as SitesFiltersForm,
  )

  const hasUnappliedChanges = computed(
    () =>
      JSON.stringify(formValues.value) !== JSON.stringify(appliedFilters.value),
  )

  const hasActiveFilters = computed(
    () =>
      JSON.stringify(appliedFilters.value) !== JSON.stringify(defaultFilters),
  )

  // ------------- 👇 ACA ESTABA EL PROBLEMA REAL 👇 -------------
  const apiParams = computed<ApiSitesApiGetAllSitesRequest>(() => {
    const f = appliedFilters.value

    return {
      nameOrDescription: f.search?.trim() || undefined, // <-- CORRECTO
      city: f.city?.trim() || undefined,
      province: f.province ?? undefined,
      tags: f.tags ? [f.tags] : undefined,
      favorite: f.favorites ? true : undefined,
      orderBy: (f.orderBy as GetAllSitesOrderByEnum) || undefined,
      lat: f.lat ?? undefined,
      lon: f.lon ?? undefined,
      radius: f.radius ?? undefined,
      page: 1,
      perPage: 24,
    }
  })

  // -------------------------------------------------------------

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
    value: SitesFiltersForm[K],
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
    updateField,
  }
}
