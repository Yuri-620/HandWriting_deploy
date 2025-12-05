<template>
  <div class="main-view">
    <el-container>
      <!-- 左侧配置面板 -->
      <el-aside width="400px" class="config-aside">
        <ConfigPanel
          v-model:params="renderParams"
          :fonts="fonts"
          :backgrounds="backgrounds"
          :loading="loading"
          @render="handleRender"
          @export="handleExport"
        />
      </el-aside>

      <!-- 右侧预览区域 -->
      <el-main class="preview-main">
        <PreviewCanvas
          :image-url="previewImageUrl"
          :loading="loading"
        />
      </el-main>
    </el-container>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { ElMessage } from 'element-plus'
import { debounce } from 'lodash'
import ConfigPanel from '../components/ConfigPanel.vue'
import PreviewCanvas from '../components/PreviewCanvas.vue'
import { renderImage, getFonts, getBackgrounds, getDownloadUrl } from '../api/handwriting'

// 字体和背景列表
const fonts = ref([])
const backgrounds = ref([])

// 渲染参数
const renderParams = ref({
  text: '花费了一天，跟gpt3.5对话进百句，修修改改，最终做成这样的效果。\n我的字迹一直很差，我也很讨厌写字，我花费了很多时间在练字上但我的字迹不好反坏。所以当我看到生成手写字图片的可能时，我便开始了迫不及待地尝试。\n做到一半的时候我突然想到网上有没有已经做出来的。确实有，有点小失望，但又细看了一下发现它的应该操作比我的复杂点，所以我又继续做完就是现在的效果。',
  background: 'letter.png',
  font: 'hand.ttf',
  font_size: 16,
  font_color: '#000000',
  font_weight: 500,
  x: 0,
  y: 0,
  text_width: 500,
  text_height: 800,
  letter_spacing: 0.1,
  line_spacing: 1.2
})

// 预览图片URL
const previewImageUrl = ref('')
const currentImageId = ref('')
const loading = ref(false)

// 加载字体和背景列表
onMounted(async () => {
  try {
    const [fontsData, backgroundsData] = await Promise.all([
      getFonts(),
      getBackgrounds()
    ])

    fonts.value = fontsData.fonts || []
    backgrounds.value = backgroundsData.backgrounds || []

    // 自动渲染一次预览
    await handleRender()
  } catch (error) {
    ElMessage.error(`加载资源失败: ${error.message}`)
  }
})

// 渲染图片
const handleRender = async () => {
  loading.value = true
  try {
    const result = await renderImage(renderParams.value)
    if (result.success) {
      currentImageId.value = result.image_id
      previewImageUrl.value = getDownloadUrl(result.image_id)
    } else {
      ElMessage.error(result.error || '渲染失败')
    }
  } catch (error) {
    ElMessage.error(`渲染失败: ${error.message}`)
  } finally {
    loading.value = false
  }
}

// 导出图片
const handleExport = () => {
  if (!currentImageId.value) {
    ElMessage.warning('请先渲染图片')
    return
  }

  const url = getDownloadUrl(currentImageId.value)
  const a = document.createElement('a')
  a.href = url
  a.download = `handwriting-${Date.now()}.png`
  document.body.appendChild(a)
  a.click()
  document.body.removeChild(a)

  ElMessage.success('图片已开始下载')
}

// 监听参数变化，自动重新渲染（防抖）
const debouncedRender = debounce(handleRender, 1000)

watch(
  () => renderParams.value,
  () => {
    debouncedRender()
  },
  { deep: true }
)
</script>

<style scoped>
.main-view {
  width: 100%;
  height: 100vh;
  overflow: hidden;
}

.el-container {
  height: 100%;
}

.config-aside {
  height: 100%;
  overflow-y: auto;
  border-right: 1px solid var(--border-base);
  background-color: var(--bg-color);
  padding: 0;
}

.preview-main {
  height: 100%;
  padding: 0;
  background-color: var(--bg-page);
  overflow: hidden;
}
</style>
