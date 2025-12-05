<template>
  <div class="config-panel">
    <div class="panel-header">
      <h2>手写字体生成器</h2>
    </div>

    <el-scrollbar class="panel-content">
      <el-form label-position="top" class="config-form">
        <!-- 背景配置 -->
        <el-form-item label="背景图片">
          <el-select
            v-model="localParams.background"
            placeholder="选择背景图片"
            style="width: 100%"
          >
            <el-option
              v-for="bg in backgrounds"
              :key="bg.name"
              :label="bg.name"
              :value="bg.name"
            >
              <div class="bg-option">
                <img
                  :src="getBackgroundPreview(bg.name)"
                  class="bg-thumbnail"
                  alt=""
                />
                <span>{{ bg.name }}</span>
              </div>
            </el-option>
          </el-select>
          <el-button
            style="width: 100%; margin-top: 8px"
            @click="showBgCreator = true"
          >
            创建纯色背景
          </el-button>
        </el-form-item>

        <!-- 字体配置 -->
        <el-form-item label="字体">
          <el-select
            v-model="localParams.font"
            placeholder="选择字体"
            style="width: 100%"
          >
            <el-option
              v-for="font in fonts"
              :key="font.name"
              :label="font.display_name"
              :value="font.name"
            />
          </el-select>
        </el-form-item>

        <!-- 字体颜色 -->
        <el-form-item label="字体颜色">
          <el-color-picker v-model="localParams.font_color" show-alpha />
          <span class="color-value">{{ localParams.font_color }}</span>
        </el-form-item>

        <!-- 文本内容 -->
        <el-form-item label="要显示的文字">
          <el-input
            v-model="localParams.text"
            type="textarea"
            :rows="8"
            placeholder="输入要显示的文字"
          />
          <el-button
            style="width: 100%; margin-top: 8px"
            @click="showWordUploader = true"
          >
            <el-icon><Upload /></el-icon>
            上传 Word 文档
          </el-button>
        </el-form-item>

        <!-- 坐标位置 -->
        <el-divider>位置和尺寸</el-divider>

        <el-form-item label="文字坐标 X">
          <el-slider
            v-model="localParams.x"
            :min="0"
            :max="2000"
            :step="1"
            show-input
          />
        </el-form-item>

        <el-form-item label="文字坐标 Y">
          <el-slider
            v-model="localParams.y"
            :min="0"
            :max="3000"
            :step="1"
            show-input
          />
        </el-form-item>

        <el-form-item label="文字显示宽度">
          <el-slider
            v-model="localParams.text_width"
            :min="10"
            :max="2000"
            :step="1"
            show-input
          />
        </el-form-item>

        <el-form-item label="文字显示高度">
          <el-slider
            v-model="localParams.text_height"
            :min="10"
            :max="2000"
            :step="1"
            show-input
          />
        </el-form-item>

        <!-- 字体样式 -->
        <el-divider>字体样式</el-divider>

        <el-form-item label="文字大小">
          <el-slider
            v-model="localParams.font_size"
            :min="1"
            :max="100"
            :step="1"
            show-input
          />
        </el-form-item>

        <el-form-item label="文字粗细">
          <el-slider
            v-model="localParams.font_weight"
            :min="100"
            :max="1000"
            :step="100"
            show-input
          />
        </el-form-item>

        <el-form-item label="字体间距">
          <el-slider
            v-model="localParams.letter_spacing"
            :min="-1"
            :max="1"
            :step="0.05"
            show-input
          />
        </el-form-item>

        <el-form-item label="行间距">
          <el-slider
            v-model="localParams.line_spacing"
            :min="1"
            :max="4"
            :step="0.05"
            show-input
          />
        </el-form-item>

        <!-- 操作按钮 -->
        <el-form-item>
          <el-button
            type="primary"
            :loading="loading"
            style="width: 100%"
            @click="$emit('render')"
          >
            <el-icon><Refresh /></el-icon>
            重新渲染
          </el-button>
          <el-button
            type="success"
            style="width: 100%; margin-top: 8px"
            @click="$emit('export')"
          >
            <el-icon><Download /></el-icon>
            导出图片 (Ctrl+S)
          </el-button>
        </el-form-item>
      </el-form>
    </el-scrollbar>

    <!-- 背景创建器对话框 -->
    <BackgroundCreator
      v-model:visible="showBgCreator"
      @created="handleBgCreated"
    />

    <!-- Word 上传对话框 -->
    <WordUploader
      v-model:visible="showWordUploader"
      @uploaded="handleWordUploaded"
    />
  </div>
</template>

<script setup>
import { ref, watch } from 'vue'
import { Upload, Refresh, Download } from '@element-plus/icons-vue'
import { getBackgroundPreview } from '../api/handwriting'
import BackgroundCreator from './BackgroundCreator.vue'
import WordUploader from './WordUploader.vue'

const props = defineProps({
  params: {
    type: Object,
    required: true
  },
  fonts: {
    type: Array,
    default: () => []
  },
  backgrounds: {
    type: Array,
    default: () => []
  },
  loading: {
    type: Boolean,
    default: false
  }
})

const emit = defineEmits(['update:params', 'render', 'export'])

const localParams = ref({ ...props.params })
const showBgCreator = ref(false)
const showWordUploader = ref(false)
const isUpdatingFromParent = ref(false)

// 监听参数变化并同步到父组件
watch(
  () => localParams.value,
  (newVal) => {
    if (!isUpdatingFromParent.value) {
      emit('update:params', newVal)
    }
  },
  { deep: true }
)

// 监听父组件参数变化
watch(
  () => props.params,
  (newVal) => {
    isUpdatingFromParent.value = true
    localParams.value = { ...newVal }
    // 使用 nextTick 确保在下一个 tick 重置标志
    setTimeout(() => {
      isUpdatingFromParent.value = false
    }, 0)
  },
  { deep: true }
)

// 处理背景创建完成
const handleBgCreated = (bgName) => {
  localParams.value.background = bgName
  showBgCreator.value = false
}

// 处理 Word 上传完成
const handleWordUploaded = (text) => {
  localParams.value.text = text
  showWordUploader.value = false
}
</script>

<style scoped>
.config-panel {
  height: 100%;
  display: flex;
  flex-direction: column;
  background-color: #fff;
}

.panel-header {
  padding: 20px;
  border-bottom: 1px solid var(--border-base);
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.panel-header h2 {
  margin: 0;
  font-size: 20px;
  color: #fff;
  text-align: center;
}

.panel-content {
  flex: 1;
  height: 0;
}

.config-form {
  padding: 20px;
}

.bg-option {
  display: flex;
  align-items: center;
  gap: 10px;
}

.bg-thumbnail {
  width: 40px;
  height: 30px;
  object-fit: cover;
  border-radius: 4px;
  border: 1px solid var(--border-base);
}

.color-value {
  margin-left: 10px;
  color: var(--text-secondary);
  font-family: monospace;
}

:deep(.el-form-item) {
  margin-bottom: 20px;
}

:deep(.el-form-item__label) {
  font-weight: 500;
  color: var(--text-primary);
}

:deep(.el-divider__text) {
  background-color: #fff;
  font-weight: 600;
  color: var(--primary-color);
}
</style>
