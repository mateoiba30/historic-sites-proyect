<script setup lang="ts">
import { ref, onMounted } from 'vue'
import SitesGrid from '@/components/sites/SitesGrid.vue'
import SitesFilters from '@/components/sites/SitesFilters.vue'
import { useRouter } from 'vue-router'

// Cliente generado por OpenAPI
import { Configuration, ApiSitesApi } from '@/api/_generated'

const router = useRouter()

// Estado
const sites = ref<any[]>([])
const filteredSites = ref<any[]>([])
const page = ref(1)
const perPage = ref(8)

// Instancia del cliente
const api = new ApiSitesApi(
  new Configuration({
    basePath: import.meta.env.VITE_API_BASE_URL || 'http://localhost:5000'
  })
)

// Carga inicial
onMounted(() => {
  fetchSites().catch(err => console.error(err))
})

/**
 * fetchSites → adaptado a tu API REAL
 */
async function fetchSites(params: Record<string, any> = {}) {
  try {
    const result = await api.apiSitesGet(
      params.search ?? undefined,   // name
      undefined,                    // description
      params.city ?? undefined,     // city
      params.province ?? undefined, // province (string OK)
      params.tags ?? undefined,     // tags (string o lista)
      undefined,                    // orderBy
      undefined,                    // lat
      undefined,                    // lon
      undefined,                    // radius
      params.page ?? page.value,
      params.perPage ?? perPage.value
    )

    const payload = result.data ?? result
    const list = payload?.data ?? []

    sites.value = Array.isArray(list) ? list : []
    filteredSites.value = [...sites.value]

  } catch (err) {
    console.error('Error cargando sitios desde API:', err)
    sites.value = []
    filteredSites.value = []
  }
}

/**
 * handleSearch → SOLO envía los filtros que tu API realmente acepta
 */
async function handleSearch(filters: any) {
  await fetchSites({
    search: filters.search || undefined,
    city: filters.city || undefined,
    province: filters.province || undefined,
    tags: filters.tags || undefined, // queda string o lista
    page: 1,
    perPage: perPage.value
  })

  // actualizar URL
  const query: Record<string, string> = {}
  if (filters.search) query.search = filters.search
  if (filters.city) query.city = filters.city
  if (filters.province) query.province = filters.province
  if (filters.tags) query.tags = filters.tags

  router.push({ name: 'sites.index', query }).catch(() => {})
}

function handleCreate() {
  alert('Crear sitio pendiente')
}
</script>

<template>
  <!-- HEADER -->
  <div class="flex justify-between items-center w-full px-6 mt-4">
    <div class="flex items-center space-x-4">
      <button
        class="px-4 py-2 rounded-lg shadow-md bg-gray-500 hover:bg-gray-600 text-white"
      >
        ⭐ Favoritos
      </button>
    </div>

    <button
      @click="handleCreate"
      class="bg-gray-500 hover:bg-gray-600 text-white px-4 py-2 rounded-lg shadow-md"
    >
      ➕ Crear Sitio
    </button>
  </div>

  <!-- FILTROS + GRID -->
  <div class="flex justify-center w-full">
    <div class="flex flex-col items-center space-y-4 w-full max-w-6xl mt-4 px-4">
      <SitesFilters @search="handleSearch" />
      <SitesGrid :sites="filteredSites" />
    </div>
  </div>
</template>




