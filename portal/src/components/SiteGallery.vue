<script setup lang="ts">
import { ref, watch } from 'vue'
import {
  Carousel,
  CarouselContent,
  CarouselItem,
  CarouselNext,
  CarouselPrevious,
  type CarouselApi,
} from '@/components/ui/carousel/index'
import { cn } from '@/lib/utils'
import type { SiteImage } from '@/api/_generated'

defineProps<{
  images?: SiteImage[]
}>()

// Referencias para las APIs de los carruseles
const mainEmblaApi = ref<CarouselApi | undefined>()
const thumbEmblaApi = ref<CarouselApi | undefined>()

// Índice de la imagen seleccionada
const selectedIndex = ref(0)

// Sincronización: cuando cambia el carrusel principal
watch(
  mainEmblaApi,
  (mainApi) => {
    if (!mainApi) return

    const onSelect = () => {
      const selected = mainApi.selectedScrollSnap()
      selectedIndex.value = selected

      // Sincronizar el carrusel de miniaturas
      if (thumbEmblaApi.value) {
        thumbEmblaApi.value.scrollTo(selected)
      }
    }

    // Limpiar listeners anteriores si existen
    mainApi.off('select', onSelect)
    mainApi.on('select', onSelect)
    onSelect() // Llamar inmediatamente para establecer el estado inicial
  },
  { immediate: true },
)

// Sincronización: cuando se hace clic en un thumbnail
const onThumbClick = (index: number) => {
  if (mainEmblaApi.value) {
    mainEmblaApi.value.scrollTo(index)
  }
}

// Función para inicializar el carrusel principal
const initMainCarousel = (api: CarouselApi | undefined) => {
  if (!api) return
  mainEmblaApi.value = api
}

// Función para inicializar el carrusel de miniaturas
const initThumbCarousel = (api: CarouselApi | undefined) => {
  if (!api) return
  thumbEmblaApi.value = api
}
</script>

<template>
  <div v-if="images && images.length > 0" class="w-full space-y-4">
    <Carousel
      class="w-full mb-24"
      :opts="{
        loop: true,
        align: 'start',
      }"
      @init-api="initMainCarousel"
    >
      <CarouselContent>
        <CarouselItem v-for="(image, index) in images" :key="index" class="pl-0">
          <div class="relative w-full aspect-video overflow-hidden rounded-lg bg-muted">
            <img
              :src="image.image_url"
              :alt="image.title || `Imagen ${index + 1} del sitio`"
              :title="image.title"
              class="w-full h-full object-cover"
            />
          </div>
        </CarouselItem>
      </CarouselContent>
      <CarouselPrevious />
      <CarouselNext />
    </Carousel>

    <!-- Carrusel de Miniaturas -->
    <Carousel
      v-if="images.length > 1"
      class="w-full"
      :opts="{
        loop: false,
        align: 'start',
        containScroll: 'keepSnaps',
        dragFree: true,
      }"
      @init-api="initThumbCarousel"
    >
      <template #default>
        <CarouselContent class="-ml-2">
          <CarouselItem
            v-for="(image, index) in images"
            :key="index"
            class="pl-2 basis-1/4 sm:basis-1/5 md:basis-1/6 lg:basis-1/8"
          >
            <button
              type="button"
              :class="
                cn(
                  'relative w-full aspect-square overflow-hidden rounded-md border-2 transition-all hover:opacity-80',
                  selectedIndex === index
                    ? 'border-primary ring-2 ring-primary ring-offset-2'
                    : 'border-transparent opacity-60',
                )
              "
              @click="onThumbClick(index)"
            >
              <img
                :src="image.image_url"
                :alt="image.title || `Miniatura ${index + 1}`"
                class="w-full h-full object-cover"
              />
            </button>
          </CarouselItem>
        </CarouselContent>
      </template>
    </Carousel>
  </div>
</template>
