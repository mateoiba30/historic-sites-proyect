<script setup lang="ts">
import { RouterLink } from 'vue-router'
import { Star } from 'lucide-vue-next'
import Text from './Text.vue' 
import { Card, CardContent, CardTitle } from '@/components/ui/card/index' 

interface Site {
  id: number
  name: string
  coverImageUrl: string
  city: string
  province: string
  rating?: number | null 
}

const props = defineProps<{
  site: Site
}>()


const detailRoute = { name: 'SiteDetail', params: { id: String(props.site.id) } }
</script>

<template>
  <RouterLink 
    :to="detailRoute" 
    class="block w-full h-full" 
    aria-label="Ver detalles del sitio"
  >
    <Card 
      class="w-full h-full overflow-hidden hover:shadow-lg transition-shadow duration-300 dark:hover:shadow-primary/50"
    >
      <div class="relative w-full aspect-video bg-muted/50 overflow-hidden">
        <img
          :src="site.coverImageUrl"
          :alt="`Imagen de portada de ${site.name}`"
          class="w-full h-full object-cover transition-transform duration-500 hover:scale-105"
          loading="lazy"
        />
      </div>

      <CardContent class="p-4">
        <CardTitle class="text-lg font-semibold truncate mb-1">
          {{ site.name }}
        </CardTitle>

        <Text variant="muted-sm" class="block mb-2">
          {{ site.city }}, {{ site.province }}
        </Text>

        <div v-if="site.rating" class="flex items-center text-sm text-primary">
          <Star class="w-4 h-4 fill-primary me-1" />
          <Text variant="p" class="font-medium">
            {{ site.rating.toFixed(1) }}
          </Text>
          <Text variant="muted-sm" class="ms-1">({{ site.rating > 0 ? '5' : '0' }})</Text>
        </div>
      </CardContent>
    </Card>
  </RouterLink>
</template>