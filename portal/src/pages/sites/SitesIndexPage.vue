<script setup lang="ts">
import { ref } from 'vue'
import SitesGrid from '@/components/sites/SitesGrid.vue'
import { useRouter } from 'vue-router'
import SitesFilters from '@/components/sites/SitesFilters.vue'

const router = useRouter()
const demoSites = [
    { id: 1, name: "Museo Histórico Nacional", coverImageUrl: "https://placehold.co/400x225/A9A9A9/FFFFFF?text=ID+1", city: "Buenos Aires", province: "CABA", rating: 4.8 },
    { id: 2, name: "Cabildo de Córdoba", coverImageUrl: "https://placehold.co/400x225/808080/FFFFFF?text=ID+2", city: "Córdoba", province: "Córdoba", rating: 4.5 },
    { id: 3, name: "Casa Histórica de Tucumán", coverImageUrl: "https://placehold.co/400x225/36454F/FFFFFF?text=ID+3", city: "San Miguel", province: "Tucumán", rating: 4.9 },
    { id: 4, name: "Estancia Jesuítica", coverImageUrl: "https://placehold.co/400x225/00008B/FFFFFF?text=ID+4", city: "Alta Gracia", province: "Córdoba", rating: null },
    { id: 5, name: "Catedral de Mar del Plata", coverImageUrl: "https://placehold.co/400x225/556B2F/FFFFFF?text=ID+5", city: "Mar del Plata", province: "Buenos Aires", rating: 4.2 },
    { id: 6, name: "Museo Histórico Nacional", coverImageUrl: "https://placehold.co/400x225/A9A9A9/FFFFFF?text=ID+6", city: "Buenos Aires", province: "CABA", rating: 4.8 },
    { id: 7, name: "Cabildo de Córdoba", coverImageUrl: "https://placehold.co/400x225/808080/FFFFFF?text=ID+7", city: "Córdoba", province: "Córdoba", rating: 4.5 },
  ]

const filteredSites = ref([...demoSites])

function handleSearch(filters: any) {
  const q = (s: string | undefined) => (s ?? '').toLowerCase()
  const searchTerm = (filters.search ?? '').toLowerCase().trim()
  const selectedTags: string[] = Array.isArray(filters.tags)
    ? filters.tags
    : filters.tags
    ? [filters.tags]
    : []

  // 🔍 filtrado local
  filteredSites.value = demoSites.filter(site => {
    if (searchTerm && !q(site.name).includes(searchTerm)) return false
    if (filters.province && site.province !== filters.province) return false
    if (filters.city && site.city !== filters.city) return false
    if (filters.favorites && !site.favorite) return false
    if (selectedTags.length) {
      const siteTags = site.tags ?? []
      if (!selectedTags.every(t => siteTags.includes(t))) return false
    }
    return true
  })

  // 🔗 actualiza URL (opcional)
  const query: Record<string, string> = {}
  if (filters.search) query.search = filters.search
  if (filters.city) query.city = filters.city
  if (filters.province) query.province = filters.province
  if (filters.favorites) query.favorites = '1'
  if (selectedTags.length) query.tags = selectedTags.join(',')

  router.push({ name: 'sites.index', query }).catch(() => {})
}
</script>

<template>
  <div class="flex flex-col items-center space-y-4 w-full max-w-6xl mt-4 px-4">
    <!-- ahora emitimos solo al hacer click Buscar -->
    <SitesFilters @search="handleSearch" />

    <!-- pasamos los sitios filtrados al grid -->
    <SitesGrid :sites="filteredSites" />
  </div>
</template>


