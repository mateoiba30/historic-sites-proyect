<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { Search, ChevronDown } from 'lucide-vue-next' //para el CTA
import Text from './Text.vue'
import { Input } from '@/components/ui/input/index'
import { Button } from '@/components/ui/button/index'
import SitesFilters from '@/components/sites/SitesFilters.vue'


const router = useRouter()
const searchTerm = ref('')

//lógica de búsqueda
function handleSearch() {
  if (searchTerm.value.trim() !== '') {
    router.push({
      name: 'sites.index',
      query: { search: searchTerm.value.trim() },
    })
  }
}

//función de Llamada a la Acción (CTA) para bajar a las secciones destacadas.
function scrollToHighlights() {
  const highlights = document.getElementById('highlight-sections')
  if (highlights) {
    highlights.scrollIntoView({ behavior: 'smooth' })
  }
}

function handleFilterChange(filters: any) {
  const query: Record<string, string> = {}

  if (filters.search) query.search = filters.search
  if (filters.city) query.city = filters.city
  if (filters.province) query.province = filters.province
  if (filters.favorites) query.favorites = '1'
  if (filters.tags?.length) query.tags = filters.tags.join(',')

  router.push({ name: 'sites.index', query })
}

</script>

<template>
  <div 
    class="relative min-h-[85vh] overflow-hidden flex px-4"
  >
    <div 
      class="absolute inset-0 bg-cover bg-bottom" 
      style="background-image: url('/images/Imagen2.jpeg');"
    >
      <div 
        class="absolute inset-0 bg-gradient-to-t from-zinc-900/80 via-zinc-900/50 to-transparent"
      ></div>
    </div>

    <div class="relative z-10 flex flex-col items-center justify-center grow text-white">
        
        <Text variant="h1" class="text-center mb-6 max-w-4xl text-5xl md:text-6xl font-extrabold shadow-text text-balance">
            HISTORI.AR<br> LUGARES CON HISTORIA
        </Text>
        <Text variant="h4" class="text-center mb-10 max-w-2xl text-gray-300 font-light">
            Explora sitios históricos, y descubri las maravillas que guarda el pasado
        </Text>

        <div class="flex items-center space-x-2 w-full max-w-xl">
          <Input
            v-model="searchTerm"
            type="text"
            placeholder="Busca una ciudad, un sitio o un tema..."
            class="h-14 text-lg flex-grow border-2 border-primary/50 bg-white/90 text-gray-900 focus:bg-white transition-colors"
            @keyup.enter="handleSearch"
          />
          <Button @click="handleSearch" class="h-14 w-14 bg-primary hover:bg-primary/90" aria-label="Buscar">
            <Search class="h-6 w-6" />
          </Button>
        </div>

        <div class="flex flex-col items-center space-y-4 w-full max-w-xl mt-4">
          <SitesFilters @filterChange="handleFilterChange" />
        </div>

        <div class="absolute bottom-0 text-center">
            <Text variant="p" class="mb-2 text-gray-200">Ver destacados</Text>
            <Button 
                variant="outline" 
                size="icon" 
                class="rounded-full w-12 h-12 bg-white/10 hover:bg-white/20 border-white text-white animate-bounce" 
                @click="scrollToHighlights"
                aria-label="Ver secciones destacadas"
            >
              <ChevronDown class="w-6 h-6" />
            </Button>
        </div>
    </div>
  </div>
</template>