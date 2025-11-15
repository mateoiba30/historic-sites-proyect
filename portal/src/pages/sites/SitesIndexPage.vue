<script setup lang="ts">
import { ref } from 'vue'
import SitesGrid from '@/components/sites/SitesGrid.vue'
import { useRouter } from 'vue-router'
import SitesFilters from '@/components/sites/SitesFilters.vue'


//todo lo de abajo es para ver como quedaba y funcionaba en modo ejemplo
const router = useRouter()
const demoSites = [
    { id: 1, name: "Museo Histórico Nacional", coverImageUrl: "https://placehold.co/400x225/A9A9A9/FFFFFF?text=ID+1", city: "Buenos Aires", province: "CABA",tags: "Museo", rating: 4.8 },
    { id: 2, name: "Cabildo de Córdoba", coverImageUrl: "https://placehold.co/400x225/808080/FFFFFF?text=ID+2", city: "Córdoba", province: "Córdoba",tags: "Cabildo", rating: 4.5 },
    { id: 3, name: "Casa Histórica de Tucumán", coverImageUrl: "https://placehold.co/400x225/36454F/FFFFFF?text=ID+3", city: "San Miguel", province: "Tucumán",tags: "Casa Histórica", rating: 4.9 },
    { id: 4, name: "Estancia Jesuítica", coverImageUrl: "https://placehold.co/400x225/00008B/FFFFFF?text=ID+4", city: "Alta Gracia", province: "Córdoba",tags: "Estancia", rating: null },
    { id: 5, name: "Catedral de Mar del Plata", coverImageUrl: "https://placehold.co/400x225/556B2F/FFFFFF?text=ID+5", city: "Mar del Plata", province: "Buenos Aires", tags: "Catedral", rating: 4.2 },
    { id: 6, name: "Museo Histórico Nacional", coverImageUrl: "https://placehold.co/400x225/A9A9A9/FFFFFF?text=ID+6", city: "Buenos Aires", province: "CABA",tags: "Museo", rating: 4.8 },
    { id: 7, name: "Museo de Córdoba", coverImageUrl: "https://placehold.co/400x225/808080/FFFFFF?text=ID+7", city: "Córdoba", province: "Córdoba", tags: "Cabildo", rating: 4.5 },
  ]

const filteredSites = ref([...demoSites])

function handleSearch(filters: any) {
  const q = (s: string | undefined) => (s ?? '').toLowerCase()
  const searchTerm = (filters.search ?? '').toLowerCase().trim()

  // filtrado local
  filteredSites.value = demoSites.filter(site => {
    if (searchTerm && !q(site.name).includes(searchTerm)) return false
    if (filters.province && site.province !== filters.province) return false
    if (filters.city && site.city !== filters.city) return false
    if (filters.favorites && !site.favorite) return false
    if (filters.tags && site.tags !== filters.tags) return false
    return true
  })

  // actualiza URL (opcional)
  const query: Record<string, string> = {}
  if (filters.search) query.search = filters.search
  if (filters.city) query.city = filters.city
  if (filters.province) query.province = filters.province
  if (filters.tags) query.tags = filters.tags
  if (filters.favorites) query.favorites = '1'

  router.push({ name: 'sites.index', query }).catch(() => {})
}

function handleCreate() {
  alert('🛠️ Función de crear sitio (pendiente de implementar)')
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





