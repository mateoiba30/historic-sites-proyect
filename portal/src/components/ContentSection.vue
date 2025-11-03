<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import Text from './Text.vue'
import SiteCard from './SiteCard.vue' 
import { Button } from '@/components/ui/button/index' 
import {
  Carousel,
  CarouselContent,
  CarouselItem,
  CarouselNext,
  CarouselPrevious,
} from '@/components/ui/carousel/index' 

interface Site { /* ... definición de Site ... */ } 

const props = defineProps<{
  title: string
  viewAllRouteName: string 
  viewAllQuery?: Record<string, string> 
}>()

const sites = ref<any[]>([]) // Usamos 'any' para simplificar, idealmente usa el tipo Site
const isLoading = ref(true)

const fetchSites = async () => {
  isLoading.value = true
  await new Promise(resolve => setTimeout(resolve, 800)) 
  
  const demoSites = [
    { id: 1, name: "Museo Histórico Nacional", coverImageUrl: "https://placehold.co/400x225/A9A9A9/FFFFFF?text=ID+1", city: "Buenos Aires", province: "CABA", rating: 4.8 },
    { id: 2, name: "Cabildo de Córdoba", coverImageUrl: "https://placehold.co/400x225/808080/FFFFFF?text=ID+2", city: "Córdoba", province: "Córdoba", rating: 4.5 },
    { id: 3, name: "Casa Histórica de Tucumán", coverImageUrl: "https://placehold.co/400x225/36454F/FFFFFF?text=ID+3", city: "San Miguel", province: "Tucumán", rating: 4.9 },
    { id: 4, name: "Estancia Jesuítica", coverImageUrl: "https://placehold.co/400x225/00008B/FFFFFF?text=ID+4", city: "Alta Gracia", province: "Córdoba", rating: null },
    { id: 5, name: "Catedral de Mar del Plata", coverImageUrl: "https://placehold.co/400x225/556B2F/FFFFFF?text=ID+5", city: "Mar del Plata", province: "Buenos Aires", rating: 4.2 },
  ]
  
  sites.value = demoSites 
  isLoading.value = false
}

onMounted(fetchSites)
</script>

<template>
  <section class="mb-10">
    <div class="flex justify-between items-center mb-4">
      <Text variant="h3" class="text-2xl font-semibold">
        {{ title }}
      </Text>
      <Button :as="RouterLink" :to="{ name: viewAllRouteName, query: viewAllQuery }" variant="link" class="p-0 h-auto">
        Ver todos >
      </Button>
    </div>

    <div v-if="isLoading" class="grid grid-cols-2 md:grid-cols-4 gap-4">
      <div v-for="n in 4" :key="n" class="w-full aspect-video bg-muted/50 rounded-lg animate-pulse h-[200px]"></div>
    </div>
    
    <div v-else>
      <Carousel class="w-full">
        <CarouselContent class="-ml-4"> 
          
          <CarouselItem 
            v-for="site in sites" 
            :key="site.id" 
        
            class="pl-4 basis-full sm:basis-1/2 md:basis-1/3 lg:basis-1/4" 
          >
            <SiteCard :site="site" />
          </CarouselItem>
        </CarouselContent>
        
        <CarouselPrevious />
        <CarouselNext />
        
      </Carousel>
    </div>
  </section>
</template>