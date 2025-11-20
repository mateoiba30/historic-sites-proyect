<script setup lang="ts">
import { RouterLink } from 'vue-router'
import { Star } from 'lucide-vue-next'
import Text from './Text.vue'
import { Card, CardContent, CardTitle } from '@/components/ui/card/index'
import type { Site } from '@/api/_generated'

const props = defineProps<{
  site: Site
}>()
</script>

<template>
  <RouterLink
    :to="{ name: 'sites.show', params: { siteId: String(props.site.id) } }"
    :aria-label="`Ver sitio '${site.name}'`"
  >
    <Card
      class="group w-full h-full overflow-hidden hover:border-primary transition-border duration-300 py-0 gap-0"
    >
      <div class="relative w-full aspect-video bg-muted/50 overflow-hidden">
        <img
          :src="site.cover_image_url"
          :alt="`Imagen de portada de ${site.name}`"
          class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
          loading="lazy"
        />
      </div>

      <CardContent class="p-4">
        <CardTitle class="text-lg font-semibold truncate mb-1">
          {{ site.name }}
        </CardTitle>

        <Text variant="muted-sm" class="block mb-2.5 truncate"> {{ site.city }}, {{ site.province }} </Text>

        <div v-if="site.rating_amount > 0" class="flex items-center text-sm text-primary">
          <Star class="w-4 h-4 fill-primary me-1" />
          <Text variant="p" class="font-medium">
            {{ site.rating_avg.toFixed(1) }}
          </Text>
          <Text variant="muted-sm" class="ms-1">({{ site.rating_amount }})</Text>
        </div>

        <Text v-else variant="muted-sm" class="italic">Sin reseñas</Text>
      </CardContent>
    </Card>
  </RouterLink>
</template>
