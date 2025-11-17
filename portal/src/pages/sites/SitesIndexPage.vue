<script setup lang="ts">
import { ref, onMounted } from 'vue'
import SitesGrid from '@/components/sites/SitesGrid.vue'
import SitesFilters from '@/components/sites/SitesFilters.vue'
import { useRouter } from 'vue-router'

// Cliente generado por OpenAPI
import { Configuration, ApiSitesApi } from '@/api/generated'

const router = useRouter()

// Estado
const sites = ref<any[]>([])
const filteredSites = ref<any[]>([])
const page = ref(1)
const perPage = ref(12)

// Instancia del cliente (usa VITE_API_BASE_URL si está definido)
const api = new ApiSitesApi(
  new Configuration({
    basePath: import.meta.env.VITE_API_BASE_URL || 'http://localhost:5000',
    // Si necesitás enviar cookies (jwt http-only) descomenta la siguiente línea:
    // baseOptions: { withCredentials: true } as any
  })
)

// Carga inicial
onMounted(() => {
  fetchSites().catch(err => console.error(err))
})

/**
 * fetchSites
 * Llama a api.apiSitesGet(...) con los parámetros ordenados según la docs:
 * (name, description, city, province, tags, orderBy, lat, lon, radius, page, perPage)
 *
 * Params aceptados (opcional): { name, city, province, tags, orderBy, page, perPage }
 * - province: la API espera un número (province id). Si tu UI pasa nombre, hay que mapearlo.
 * - tags: la API espera Array<number>. Si el filtro te da strings, intento parsearlos.
 */
async function fetchSites(params: Record<string, any> = {}) {
  try {
    const name = params.name ?? undefined
    const description = undefined
    const city = params.city ?? undefined

    // province viene como número (id) en la API; intento parsear si viene como string numérico
    let province: number | undefined = undefined
    if (params.province !== undefined && params.province !== '') {
      const provNum = Number(params.province)
      if (!Number.isNaN(provNum)) province = provNum
      // si tu UI usa nombres (ej "Buenos Aires"), deberías mapear nombre->id aquí
    }

    // tags: la API espera Array<number>
    let tags: number[] | undefined = undefined
    if (params.tags) {
      if (Array.isArray(params.tags)) {
        tags = params.tags.map((t: any) => Number(t)).filter((n: number) => !Number.isNaN(n))
      } else if (typeof params.tags === 'string') {
        // soporta "1,2,3" o un único id en string
        tags = params.tags.split(',').map(s => Number(s.trim())).filter(n => !Number.isNaN(n))
      }
    }

    const orderBy = params.orderBy ?? undefined
    const lat = undefined
    const lon = undefined
    const radius = undefined
    const p = params.page ?? page.value ?? 1
    const pp = params.perPage ?? perPage.value ?? 12

    // Llamada al método generado por OpenAPI
    const result = await api.apiSitesGet(
      name,
      description,
      city,
      province,
      tags,
      orderBy,
      lat,
      lon,
      radius,
      p,
      pp
    )

    // Según la plantilla usada, result.data es el SitesListResponse (con { data, meta })
    const payload = (result && (result.data ?? result)) as any
    const list = payload?.data ?? []
    sites.value = Array.isArray(list) ? list : []
    filteredSites.value = [...sites.value]
  } catch (err) {
    console.error('Error cargando sitios desde API:', err)
    // fallback: mantener lo que había o dejar vacío
    sites.value = []
    filteredSites.value = []
  }
}

/**
 * handleSearch
 * Si se marca "favorites", uso el endpoint /api/sites/me/favourites
 * En otro caso delego al servidor para filtrar (si aplica)
 */
async function handleSearch(filters: any) {
  try {
    // Si querés ver solo favoritos del user (usa JWT), llamo al endpoint correspondiente:
    if (filters.favorites) {
      try {
        const resFav = await api.apiSitesMeFavouritesGet(1, perPage.value)
        const payload = (resFav && (resFav.data ?? resFav)) as any
        const list = payload?.data ?? []
        sites.value = Array.isArray(list) ? list : []
        filteredSites.value = [...sites.value]
        // actualizar url
        const query: Record<string, string> = {}
        if (filters.search) query.search = filters.search
        if (filters.city) query.city = filters.city
        if (filters.province) query.province = String(filters.province)
        if (filters.tags) query.tags = String(filters.tags)
        if (filters.favorites) query.favorites = '1'
        router.push({ name: 'sites.index', query }).catch(() => {})
        return
      } catch (err) {
        console.error('Error cargando favoritos:', err)
        // caigo al filtrado genérico
      }
    }

    // Llamo al servidor usando los filtros que sí puedo mapear
    await fetchSites({
      name: filters.search ?? undefined,
      city: filters.city ?? undefined,
      province: filters.province ?? undefined, // ojo: API espera id
      tags: filters.tags ?? undefined,
      page: 1,
      perPage: perPage.value
    })

    // actualizar URL con filtros
    const query: Record<string, string> = {}
    if (filters.search) query.search = filters.search
    if (filters.city) query.city = filters.city
    if (filters.province) query.province = String(filters.province)
    if (filters.tags) query.tags = String(filters.tags)
    if (filters.favorites) query.favorites = '1'
    router.push({ name: 'sites.index', query }).catch(() => {})

  } catch (err) {
    console.error('Error en handleSearch:', err)
  }
}

function handleCreate() {
  alert('Crear sitio pendiente')
}

</script>

<template>
  <!-- HEADER CON FAVORITOS + CREAR -->
  <div class="flex justify-between items-center w-full px-6 mt-4">
    <div class="flex items-center space-x-4">
      <button
        :class="[
          'px-4 py-2 rounded-lg shadow-md transition-all duration-200',
          isFavoritesActive
            ? 'bg-yellow-400 hover:bg-yellow-500 text-gray-900'
            : 'bg-gray-500 hover:bg-gray-600 text-white'
        ]"
      >
        ⭐ Favoritos
      </button>
    </div>

    <button
      @click="handleCreate"
      class="bg-gray-500 hover:bg-gray-600 text-white px-4 py-2 rounded-lg shadow-md transition-all duration-200"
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





