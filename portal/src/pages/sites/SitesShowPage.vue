<script setup lang="ts">
import { ChevronLeft } from 'lucide-vue-next'
import { useRouter, useRoute } from 'vue-router'
import SiteGallery from '@/components/SiteGallery.vue'
import SiteHeader from '@/components/sites/SiteHeader.vue'
import SiteDescription from '@/components/sites/SiteDescription.vue'
import SiteTags from '@/components/sites/SiteTags.vue'
import SiteMap from '@/components/sites/SiteMap.vue'
import SiteReviews from '@/components/reviews/SiteReviews.vue'
import Text from '@/components/Text.vue'
import { useGetSiteById } from '@/api/sites/queries/useGetSiteByIdQuery'
import { useRouteParams } from '@/composables/useRouteParams'
import SimpleLoader from '@/components/SimpleLoader.vue'
import { Button } from '@/components/ui/button'

const router = useRouter()
const route = useRoute()
const siteId = useRouteParams('siteId', '-1', { transform: (v) => parseInt(v, 10) })

const { data, isLoading, error, isError } = useGetSiteById(siteId.value)

const goBack = () => {
  // Navegar al listado preservando los query params actuales
  router.push({
    name: 'sites.index',
    query: route.query
  })
}
</script>

<template>
  <div class="container mx-auto px-4 py-6">
    <div class="max-w-6xl mx-auto">
      <!-- Botón Volver -->
      <Button
        variant="ghost"
        size="sm"
        class="mb-4 -ml-2"
        @click="goBack"
      >
        <ChevronLeft class="w-4 h-4 mr-1" />
        Volver al listado
      </Button>

      <!-- Cargando -->
      <SimpleLoader v-if="isLoading" class="py-12" />

      <!-- Sitio no encontrado -->
      <div v-else-if="isError || !data" class="text-center py-12">
        {{ error?.name }}
        <Text variant="muted">{{ error?.message ?? 'Ocurrión un error' }}</Text>
      </div>

      <!-- Contenido del sitio -->
      <template v-else>
        <SiteHeader :site="data" />

        <div class="my-6">
          <SiteGallery :images="data.images" />
        </div>

        <SiteDescription
          :short-description="data.short_description"
          :full-description="data.full_description"
        />

        <SiteTags :tags="data.tags" />

        <SiteMap
          :lat="data.lat" 
          :lon="data.lon" 
          :name="data.name"
          :short-description="data.short_description"
        />

        <SiteReviews :site="data" />
      </template>
    </div>
  </div>
</template>
