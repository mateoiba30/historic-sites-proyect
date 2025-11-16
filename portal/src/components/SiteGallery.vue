<script setup lang="ts">
import { ref, watch, computed } from 'vue'
import {
  Carousel,
  CarouselContent,
  CarouselItem,
  CarouselNext,
  CarouselPrevious,
  type CarouselApi,
} from '@/components/ui/carousel/index'
import { cn } from '@/lib/utils'

interface ImageData {
  url: string
  alt?: string
  title?: string
}

const props = withDefaults(defineProps<{
  images: string[] | ImageData[]
}>(), {
  images: () => [],
})

// Normalizar las imágenes a un formato consistente
const normalizedImages = computed(() => {
  return props.images.map((img) => {
    if (typeof img === 'string') {
      return { url: img, alt: '', title: '' }
    }
    return img
  })
})

// Referencias para las APIs de los carruseles
const mainEmblaApi = ref<CarouselApi | undefined>()
const thumbEmblaApi = ref<CarouselApi | undefined>()

// Índice de la imagen seleccionada
const selectedIndex = ref(0)

// Sincronización: cuando cambia el carrusel principal
watch(mainEmblaApi, (mainApi) => {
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
}, { immediate: true })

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

// Verificar si hay imágenes
const hasImages = computed(() => normalizedImages.value.length > 0)
</script>

<template>
  <div v-if="hasImages" class="w-full space-y-4">
    <!-- Carrusel Principal -->
    <Carousel
      class="w-full mb-24"
      :opts="{
        loop: true,
        align: 'start',
      }"
      @init-api="initMainCarousel"
    >
      <template #default="{ carouselApi }">
        <CarouselContent>
          <CarouselItem
            v-for="(image, index) in normalizedImages"
            :key="index"
            class="pl-0"
          >
            <div class="relative w-full aspect-[16/9] overflow-hidden rounded-lg bg-muted">
              <img
                :src="image.url"
                :alt="image.alt || `Imagen ${index + 1} del sitio`"
                :title="image.title"
                class="w-full h-full object-cover"
              />
            </div>
          </CarouselItem>
        </CarouselContent>
        <CarouselPrevious />
        <CarouselNext />
      </template>
    </Carousel>

    <!-- Carrusel de Miniaturas -->
    <Carousel
      v-if="normalizedImages.length > 1"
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
            v-for="(image, index) in normalizedImages"
            :key="index"
            class="pl-2 basis-1/4 sm:basis-1/5 md:basis-1/6 lg:basis-1/8"
          >
            <button
              type="button"
              :class="cn(
                'relative w-full aspect-square overflow-hidden rounded-md border-2 transition-all hover:opacity-80',
                selectedIndex === index
                  ? 'border-primary ring-2 ring-primary ring-offset-2'
                  : 'border-transparent opacity-60'
              )"
              @click="onThumbClick(index)"
            >
              <img
                :src="image.url"
                :alt="image.alt || `Miniatura ${index + 1}`"
                class="w-full h-full object-cover"
              />
            </button>
          </CarouselItem>
        </CarouselContent>
      </template>
    </Carousel>
  </div>

  <!-- Mensaje cuando no hay imágenes -->
  <div
    v-else
    class="w-full aspect-[16/9] rounded-lg bg-muted flex items-center justify-center"
  >
    <p class="text-muted-foreground">No hay imágenes disponibles</p>
  </div>
</template>

