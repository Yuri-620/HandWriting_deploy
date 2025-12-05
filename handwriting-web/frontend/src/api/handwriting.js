import axios from 'axios'

// 配置 axios 实例
const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:5001',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json'
  }
})

// 请求拦截器
api.interceptors.request.use(
  config => {
    return config
  },
  error => {
    return Promise.reject(error)
  }
)

// 响应拦截器
api.interceptors.response.use(
  response => {
    return response.data
  },
  error => {
    const message = error.response?.data?.error || error.message || '请求失败'
    return Promise.reject(new Error(message))
  }
)

/**
 * 渲染手写文本图片
 * @param {Object} params 渲染参数
 * @returns {Promise}
 */
export const renderImage = (params) => {
  return api.post('/api/render', params)
}

/**
 * 获取字体列表
 * @returns {Promise}
 */
export const getFonts = () => {
  return api.get('/api/fonts')
}

/**
 * 获取背景列表
 * @returns {Promise}
 */
export const getBackgrounds = () => {
  return api.get('/api/backgrounds')
}

/**
 * 获取背景预览图
 * @param {string} bgName 背景图片名称
 * @returns {string} 背景图片URL
 */
export const getBackgroundPreview = (bgName) => {
  const baseURL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:5001'
  return `${baseURL}/api/bg-preview/${bgName}`
}

/**
 * 创建纯色背景
 * @param {Object} params 背景参数 {color, width, height, opacity}
 * @returns {Promise}
 */
export const createBackground = (params) => {
  return api.post('/api/create-background', params)
}

/**
 * 上传 Word 文档并提取文本
 * @param {File} file Word 文件
 * @returns {Promise}
 */
export const uploadWord = (file) => {
  const formData = new FormData()
  formData.append('file', file)

  return api.post('/api/upload/word', formData, {
    headers: {
      'Content-Type': 'multipart/form-data'
    }
  })
}

/**
 * 下载生成的图片
 * @param {string} imageId 图片ID
 * @returns {string} 下载URL
 */
export const getDownloadUrl = (imageId) => {
  const baseURL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:5001'
  return `${baseURL}/api/download/${imageId}.png`
}

export default api
