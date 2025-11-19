<script setup lang="ts">
import { RouterLink, type RouterLinkProps } from 'vue-router'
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
import type { UseQueryReturnType } from '@tanstack/vue-query'
import type { SitesListResponse } from '@/api/_generated'
import { ChevronRight } from 'lucide-vue-next'

const props = withDefaults(
  defineProps<{
    title: string
    sites: UseQueryReturnType<SitesListResponse, Error>
    viewAllRoute: RouterLinkProps['to']
    emptyMessage?: string
  }>(),
  {
    emptyMessage: 'Lo sentimos! Aún no hay sitios disponibles para esta categoría.',
  }
)

const { data, isLoading, isError } = props.sites
</script>

<template>
  <section class="mb-10">
    <div class="flex justify-between items-center mb-4">
      <Text variant="h3" class="text-2xl font-semibold">
        {{ title }}
      </Text>
      <Button
        :as="RouterLink"
        :to="viewAllRoute"
        variant="ghost"
      >
        Ver todos <ChevronRight />
      </Button>
    </div>

    <div v-if="isLoading" class="grid grid-cols-2 md:grid-cols-4 gap-4">
      <div
        v-for="n in 4"
        :key="n"
        class="w-full aspect-video bg-muted/50 rounded-lg animate-pulse h-[200px]"
      ></div>
    </div>

    <Carousel v-else-if="data?.data && data.data.length > 0" class="w-full mb-24">
      <CarouselContent class="-ml-4">
        <CarouselItem
          v-for="site in data.data"
          :key="site.id"
          class="pl-4 basis-full sm:basis-1/2 md:basis-1/3 lg:basis-1/4 pb-1"
        >
          <SiteCard :site="site" />
        </CarouselItem>
      </CarouselContent>

      <CarouselPrevious />
      <CarouselNext />
    </Carousel>

    <div v-else-if="data?.data && data.data.length === 0" class="border rounded-xl px-6 py-8 bg-card text-center mt-5 mb-10">
      <Text variant="muted">{{ emptyMessage }}</Text>
    </div>

    <Text v-else-if="isError" variant="muted-sm" class="mt-5 mb-10">
      Error al cargar los sitios
    </Text>
  </section>
</template>
