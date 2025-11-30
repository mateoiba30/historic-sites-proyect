<script setup lang="ts">
import type { SiteImage } from '@/api/_generated'
import type { CarouselApi } from '@/components/ui/carousel'

import { computed, ref, watch } from 'vue'

import { Info, Maximize } from 'lucide-vue-next'

import { Button } from '@/components/ui/button'
import {
  Carousel,
  CarouselContent,
  CarouselItem,
} from '@/components/ui/carousel'
import {
  Dialog,
  DialogClose,
  DialogContent,
  DialogFooter,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from '@/components/ui/dialog'

import { cn } from '@/lib/utils'
import Text from './Text.vue'

const props = defineProps<{
  images: SiteImage[]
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

const sortedImages = computed(() => {
  const imagesCopy = props.images.slice()
  return imagesCopy.sort((a, b) => a.order - b.order)
})
</script>

<template>
  <div v-if="images && images.length > 0">
    <Carousel
      class="w-full mb-4 rounded-lg overflow-hidden"
      :opts="{ loop: true }"
      @init-api="initMainCarousel"
    >
      <CarouselContent>
        <CarouselItem v-for="(image, i) in sortedImages" :key="i">
          <div
            class="relative w-full aspect-video overflow-hidden rounded-lg bg-muted"
          >
            <img
              :src="image.image_url"
              :alt="image.title || `Imagen ${i + 1} del sitio`"
              class="w-full h-full object-cover rounded-lg"
            />
            <div class="absolute bottom-2 right-2 space-x-2">
              <Dialog>
                <DialogTrigger as-child>
                  <Button size="sm">
                    <Info />
                    Más información
                  </Button>
                </DialogTrigger>
                <DialogContent class="sm:max-w-[425px]">
                  <DialogHeader>
                    <DialogTitle>{{ image.title }}</DialogTitle>
                  </DialogHeader>

                  <Text v-if="image.description">{{ image.description }}</Text>
                  <Text v-else variant="muted"
                    >Esta imagen no tiene descripción</Text
                  >

                  <DialogFooter>
                    <DialogClose as-child>
                      <Button variant="outline">Cerrar</Button>
                    </DialogClose>
                  </DialogFooter>
                </DialogContent>
              </Dialog>

              <Button
                size="icon-sm"
                as="a"
                :href="image.image_url"
                target="_blank"
                aria-label="Ver imagen en nueva pestaña"
              >
                <Maximize />
              </Button>
            </div>
          </div>
        </CarouselItem>
      </CarouselContent>
    </Carousel>

    <!-- Carrusel de Miniaturas -->
    <Carousel
      v-if="images.length > 1"
      :opts="{
        loop: false,
        align: 'center',
        containScroll: 'keepSnaps',
      }"
      @init-api="initThumbCarousel"
    >
      <template #default>
        <CarouselContent class="-ml-2">
          <CarouselItem
            v-for="(image, index) in sortedImages"
            :key="index"
            class="pl-2 basis-1/4 sm:basis-1/5 md:basis-1/6 lg:basis-1/8"
          >
            <button
              type="button"
              :class="
                cn(
                  'relative w-full aspect-square overflow-hidden rounded-md border-2 transition-all',
                  selectedIndex === index
                    ? 'border-primary ring-1 ring-primary ring-offset-0'
                    : 'border-transparent opacity-80 dark:opacity-30',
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
