<template>
  <div class="preview-canvas">
    <div v-if="loading" class="loading-container">
      <el-icon class="is-loading" :size="50">
        <Loading />
      </el-icon>
      <p>正在生成图片...</p>
    </div>

    <div v-else-if="imageUrl" class="image-container">
      <div class="image-wrapper">
        <img
          ref="imageRef"
          :src="imageUrl"
          alt="手写预览"
          class="preview-image"
          :style="imageStyle"
          @load="handleImageLoad"
        />
      </div>

      <div class="zoom-controls">
        <el-button-group>
          <el-button :icon="ZoomOut" @click="zoomOut" />
          <el-button @click="resetZoom">{{ Math.round(zoom * 100) }}%</el-button>
          <el-button :icon="ZoomIn" @click="zoomIn" />
        </el-button-group>
      </div>
    </div>

    <div v-else class="empty-container">
      <el-empty description="暂无预览图片">
        <template #image>
          <el-icon :size="100" color="#909399">
            <Picture />
          </el-icon>
        </template>
      </el-empty>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { Loading, Picture, ZoomIn, ZoomOut } from '@element-plus/icons-vue'

const props = defineProps({
  imageUrl: {
    type: String,
    default: ''
  },
  loading: {
    type: Boolean,
    default: false
  }
})

const imageRef = ref(null)
const zoom = ref(1)
const imageLoaded = ref(false)

const imageStyle = computed(() => ({
  transform: `scale(${zoom.value})`,
  transformOrigin: 'center center',
  transition: 'transform 0.3s ease'
}))

const handleImageLoad = () => {
  imageLoaded.value = true
  // 自动适配图片大小
  autoFitImage()
}

const autoFitImage = () => {
  if (!imageRef.value) return

  const container = imageRef.value.parentElement
  const containerWidth = container.offsetWidth
  const containerHeight = container.offsetHeight
  const imageWidth = imageRef.value.naturalWidth
  const imageHeight = imageRef.value.naturalHeight

  // 计算合适的缩放比例
  const widthRatio = containerWidth / imageWidth
  const heightRatio = containerHeight / imageHeight
  const fitZoom = Math.min(widthRatio, heightRatio, 1) * 0.9 // 留10%边距

  zoom.value = fitZoom
}

const zoomIn = () => {
  zoom.value = Math.min(zoom.value + 0.1, 3)
}

const zoomOut = () => {
  zoom.value = Math.max(zoom.value - 0.1, 0.1)
}

const resetZoom = () => {
  autoFitImage()
}
</script>

<style scoped>
.preview-canvas {
  width: 100%;
  height: 100%;
  position: relative;
  background-color: var(--bg-page);
  display: flex;
  align-items: center;
  justify-content: center;
}

.loading-container {
  text-align: center;
  color: var(--text-secondary);
}

.loading-container p {
  margin-top: 16px;
  font-size: 14px;
}

.image-container {
  width: 100%;
  height: 100%;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: auto;
}

.image-wrapper {
  max-width: 100%;
  max-height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 40px;
}

.preview-image {
  max-width: none;
  max-height: none;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
  border-radius: 4px;
  background: white;
  cursor: move;
}

.zoom-controls {
  position: absolute;
  bottom: 20px;
  right: 20px;
  background: white;
  border-radius: 4px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
  padding: 8px;
}

.empty-container {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
}

/* 滚动条样式 */
.image-container::-webkit-scrollbar {
  width: 10px;
  height: 10px;
}

.image-container::-webkit-scrollbar-track {
  background: #f1f1f1;
}

.image-container::-webkit-scrollbar-thumb {
  background: #c1c1c1;
  border-radius: 5px;
}

.image-container::-webkit-scrollbar-thumb:hover {
  background: #a8a8a8;
}
</style>
