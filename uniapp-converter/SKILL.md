---
name: uniapp-converter
description: |
  将前端项目转换为 UniApp 小程序项目，使用 Vue3 Setup + TypeScript + Sass 技术栈。
  当用户需要：
  - 将现有项目转换为 UniApp 小程序
  - 迁移 Vue/React/普通 HTML 项目到 UniApp
  - 生成兼容微信/支付宝/抖音小程序的代码
  - 创建使用 Vue3 + TypeScript + Sass 的 UniApp 项目结构
  时触发此 skill。
  支持自动转换页面路由、组件、样式、API 调用等。
---

# UniApp 项目转换器

## 概述

本 skill 用于将各种前端项目（React、Vue2、普通 HTML/JS）转换为 UniApp 小程序项目。

转换后的技术栈：

- **框架**: Vue 3
- **语法**: `<script setup>` + Composition API
- **语言**: TypeScript
- **样式**: SCSS/Sass
- **目标平台**: 微信小程序、支付宝小程序、抖音小程序、H5、App

## 转换流程

### 1. 分析源项目

首先分析输入项目的类型和结构：

```bash
# 检查项目类型
- 存在 vite.config.ts/js → React/Vue3 项目
- 存在 vue.config.js → Vue2/Vue3 项目
- 存在 next.config.* → Next.js 项目
- 存在 src/pages 或 pages 目录 → 可能已有路由结构
- 存在 package.json → 读取依赖和 scripts
```

### 2. 创建 UniApp 项目结构

在目标目录下生成标准 UniApp 项目结构：

```
output-dir/
├── src/
│   ├── pages/              # 页面目录
│   │   └── index/
│   │       └── index.vue   # 首页
│   ├── components/         # 公共组件
│   ├── utils/              # 工具函数
│   │   └── request.ts      # 封装请求
│   ├── static/             # 静态资源
│   ├── App.vue             # 应用入口
│   ├── main.ts             # 主入口
│   ├── manifest.json       # 应用配置
│   ├── pages.json          # 页面路由配置
│   └── uni.scss            # 全局样式变量
├── index.html
├── package.json
├── tsconfig.json
├── vite.config.ts
└── .gitignore
```

### 3. 核心配置文件模板

#### package.json

```json
{
  "name": "uni-preset-vue",
  "version": "0.0.0",
  "scripts": {
    "dev:custom": "uni -p",
    "dev:h5": "uni",
    "dev:h5:ssr": "uni --ssr",
    "dev:mp-alipay": "uni -p mp-alipay",
    "dev:mp-baidu": "uni -p mp-baidu",
    "dev:mp-jd": "uni -p mp-jd",
    "dev:mp-kuaishou": "uni -p mp-kuaishou",
    "dev:mp-lark": "uni -p mp-lark",
    "dev:mp-qq": "uni -p mp-qq",
    "dev:mp-toutiao": "uni -p mp-toutiao",
    "dev:mp-harmony": "uni -p mp-harmony",
    "dev:mp-weixin": "uni -p mp-weixin",
    "dev:mp-xhs": "uni -p mp-xhs",
    "dev:quickapp-webview": "uni -p quickapp-webview",
    "dev:quickapp-webview-huawei": "uni -p quickapp-webview-huawei",
    "dev:quickapp-webview-union": "uni -p quickapp-webview-union",
    "build:custom": "uni build -p",
    "build:h5": "uni build",
    "build:h5:ssr": "uni build --ssr",
    "build:mp-alipay": "uni build -p mp-alipay",
    "build:mp-baidu": "uni build -p mp-baidu",
    "build:mp-jd": "uni build -p mp-jd",
    "build:mp-kuaishou": "uni build -p mp-kuaishou",
    "build:mp-lark": "uni build -p mp-lark",
    "build:mp-qq": "uni build -p mp-qq",
    "build:mp-toutiao": "uni build -p mp-toutiao",
    "build:mp-harmony": "uni build -p mp-harmony",
    "build:mp-weixin": "uni build -p mp-weixin",
    "build:mp-xhs": "uni build -p mp-xhs",
    "build:quickapp-webview": "uni build -p quickapp-webview",
    "build:quickapp-webview-huawei": "uni build -p quickapp-webview-huawei",
    "build:quickapp-webview-union": "uni build -p quickapp-webview-union"
  },
  "dependencies": {
    "@dcloudio/uni-app": "3.0.0-5000320260312001",
    "@dcloudio/uni-app-harmony": "3.0.0-5000320260312001",
    "@dcloudio/uni-app-plus": "3.0.0-5000320260312001",
    "@dcloudio/uni-components": "3.0.0-5000320260312001",
    "@dcloudio/uni-h5": "3.0.0-5000320260312001",
    "@dcloudio/uni-mp-alipay": "3.0.0-5000320260312001",
    "@dcloudio/uni-mp-baidu": "3.0.0-5000320260312001",
    "@dcloudio/uni-mp-harmony": "3.0.0-5000320260312001",
    "@dcloudio/uni-mp-jd": "3.0.0-5000320260312001",
    "@dcloudio/uni-mp-kuaishou": "3.0.0-5000320260312001",
    "@dcloudio/uni-mp-lark": "3.0.0-5000320260312001",
    "@dcloudio/uni-mp-qq": "3.0.0-5000320260312001",
    "@dcloudio/uni-mp-toutiao": "3.0.0-5000320260312001",
    "@dcloudio/uni-mp-weixin": "3.0.0-5000320260312001",
    "@dcloudio/uni-mp-xhs": "3.0.0-5000320260312001",
    "@dcloudio/uni-quickapp-webview": "3.0.0-5000320260312001",
    "vue": "^3.4.21",
    "vue-i18n": "^9.1.9"
  },
  "devDependencies": {
    "@dcloudio/types": "^3.4.8",
    "@dcloudio/uni-automator": "3.0.0-5000320260312001",
    "@dcloudio/uni-cli-shared": "3.0.0-5000320260312001",
    "@dcloudio/uni-stacktracey": "3.0.0-5000320260312001",
    "@dcloudio/vite-plugin-uni": "3.0.0-5000320260312001",
    "@types/node": "^25.5.0",
    "@vue/runtime-core": "^3.4.21",
    "sass": "^1.98.0",
    "vite": "5.2.8"
  }
}

```

#### vite.config.ts

```typescript
import { defineConfig } from "vite";
import uni from "@dcloudio/vite-plugin-uni";

export default defineConfig({
  plugins: [uni()],
  css: {
    preprocessorOptions: {
      // define global scss variable
      scss: {
        additionalData: `@use "@/uni.scss";`,
      },
    },
  },
  resolve: {
    alias: {
      "@": "/src",
    },
  },
});
```

#### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ESNext",
    "module": "ESNext",
    "strict": true,
    "jsx": "preserve",
    "sourceMap": true,
    "resolveJsonModule": true,
    "isolatedModules": true,
    "esModuleInterop": true,
    "lib": ["ESNext", "DOM"],
    "skipLibCheck": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "baseUrl": ".",
    "paths": {
      "@/*": ["./src/*"]
    },
    "types": ["@dcloudio/types", "pinia-plugin-persist-uni", "node"]

  },
  "exclude": ["node_modules"],
  "include": ["src/**/*.ts", "src/**/*.d.ts", "src/**/*.vue"]
}
```

#### manifest.json

```json
{
  "name": "uniapp-project",
  "appid": "__UNI__XXXXXXX",
  "description": "UniApp 项目",
  "versionName": "1.0.0",
  "versionCode": 100,
  "transformPx": false,
  "app-plus": {
    "usingComponents": true,
    "splashscreen": {
      "alwaysShowBeforeRender": true,
      "waiting": true,
      "autoclose": true,
      "delay": 0
    },
    "modules": {},
    "distribute": {
      "android": {
        "permissions": ["<uses-permission android:name=\"android.permission.CHANGE_NETWORK_STATE\" />"]
      },
      "ios": {},
      "sdkConfigs": {}
    }
  },
  "quickapp": {},
  "mp-weixin": {
    "appid": "",
    "setting": {
      "urlCheck": false
    },
    "usingComponents": true
  },
  "mp-alipay": {
    "usingComponents": true
  },
  "mp-baidu": {
    "usingComponents": true
  },
  "mp-toutiao": {
    "usingComponents": true
  },
  "uniStatistics": {
    "enable": false
  },
  "vueVersion": "3"
}
```

#### pages.json

```json
{
  "pages": [
    {
      "path": "pages/index/index",
      "style": {
        "navigationBarTitleText": "首页"
      }
    }
  ],
  "globalStyle": {
    "navigationBarTextStyle": "black",
    "navigationBarTitleText": "uni-app",
    "navigationBarBackgroundColor": "#F8F8F8",
    "backgroundColor": "#F8F8F8"
  },
  "tabBar": {
    "color": "#7A7E83",
    "selectedColor": "#3cc51f",
    "borderStyle": "black",
    "backgroundColor": "#ffffff",
    "list": []
  }
}
```

#### App.vue

```vue
<script setup lang="ts">
import { onLaunch, onShow, onHide } from '@dcloudio/uni-app'

onLaunch(() => {
  console.log('App Launch')
})

onShow(() => {
  console.log('App Show')
})

onHide(() => {
  console.log('App Hide')
})
</script>

<style lang="scss">
/* 全局样式 */
@import "@/uni.scss";

page {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
}
</style>
```

#### main.ts

```typescript
import { createSSRApp } from 'vue'
import App from './App.vue'

export function createApp() {
  const app = createSSRApp(App)
  return {
    app
  }
}
```

#### uni.scss（全局 SCSS 变量）

```scss
/* 颜色变量 */
$primary: #007aff;
$success: #4cd964;
$warning: #f0ad4e;
$error: #dd524d;

/* 文字颜色 */
$text-base: #333;
$text-secondary: #666;
$text-muted: #999;

/* 背景颜色 */
$bg-base: #f8f8f8;
$bg-white: #fff;

/* 边框颜色 */
$border-base: #e5e5e5;

/* 尺寸变量 */
$font-xs: 20rpx;
$font-sm: 24rpx;
$font-base: 28rpx;
$font-lg: 32rpx;
$font-xl: 36rpx;

/* 间距 */
$spacing-xs: 10rpx;
$spacing-sm: 20rpx;
$spacing-base: 30rpx;
$spacing-lg: 40rpx;

/* 圆角 */
$radius-sm: 4rpx;
$radius-base: 8rpx;
$radius-lg: 16rpx;
$radius-round: 999rpx;
```

### 4. 代码转换规则

#### React 组件 → Vue3 组件

转换示例：

**React 源码**:

```tsx
import { useState, useEffect } from 'react'
import axios from 'axios'

interface User {
  id: number
  name: string
}

export default function UserList() {
  const [users, setUsers] = useState<User[]>([])
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    fetchUsers()
  }, [])

  const fetchUsers = async () => {
    setLoading(true)
    try {
      const res = await axios.get('/api/users')
      setUsers(res.data)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="user-list">
      {loading ? <p>Loading...</p> : (
        users.map(user => (
          <div key={user.id}>{user.name}</div>
        ))
      )}
    </div>
  )
}
```

**转换后的 Vue3**:

```vue
<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { request } from '@/utils/request'

interface User {
  id: number
  name: string
}

const users = ref<User[]>([])
const loading = ref(false)

const fetchUsers = async () => {
  loading.value = true
  try {
    const res = await request.get<User[]>('/api/users')
    users.value = res.data
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchUsers()
})
</script>

<template>
  <view class="user-list">
    <text v-if="loading">Loading...</text>
    <template v-else>
      <view v-for="user in users" :key="user.id">
        <text>{{ user.name }}</text>
      </view>
    </template>
  </view>
</template>

<style lang="scss" scoped>
.user-list {
  padding: $spacing-base;
}
</style>
```

#### Vue2 组件 → Vue3 Setup 组件

**Vue2 源码**:

```vue
<template>
  <div class="hello">
    <h1>{{ msg }}</h1>
    <button @click="increment">Count: {{ count }}</button>
  </div>
</template>

<script>
export default {
  name: 'HelloWorld',
  props: {
    msg: String
  },
  data() {
    return {
      count: 0
    }
  },
  methods: {
    increment() {
      this.count++
    }
  },
  mounted() {
    console.log('mounted')
  }
}
</script>

<style scoped>
.hello {
  text-align: center;
}
</style>
```

**转换后的 Vue3**:

```vue
<script setup lang="ts">
import { ref, onMounted } from 'vue'

interface Props {
  msg?: string
}

const props = withDefaults(defineProps<Props>(), {
  msg: ''
})

const count = ref(0)

const increment = () => {
  count.value++
}

onMounted(() => {
  console.log('mounted')
})
</script>

<template>
  <view class="hello">
    <text class="title">{{ props.msg }}</text>
    <button @click="increment">Count: {{ count }}</button>
  </view>
</template>

<style lang="scss" scoped>
.hello {
  text-align: center;
  padding: $spacing-base;

  .title {
    font-size: $font-lg;
    color: $text-base;
  }
}
</style>
```

### 5. API 请求封装

创建 `src/utils/request.ts`：

```typescript
// 封装 uni.request
interface RequestOptions<T = any> {
  url: string
  method?: 'GET' | 'POST' | 'PUT' | 'DELETE'
  data?: any
  header?: Record<string, string>
  timeout?: number
}

interface ResponseData<T = any> {
  data: T
  statusCode: number
  header: Record<string, string>
}

export const request = <T = any>(options: RequestOptions): Promise<ResponseData<T>> => {
  return new Promise((resolve, reject) => {
    uni.request({
      ...options,
      success: (res) => {
        resolve(res as ResponseData<T>)
      },
      fail: (err) => {
        reject(err)
      }
    })
  })
}

request.get = <T = any>(url: string, params?: any) => {
  return request<T>({
    url,
    method: 'GET',
    data: params
  })
}

request.post = <T = any>(url: string, data?: any) => {
  return request<T>({
    url,
    method: 'POST',
    data
  })
}

request.put = <T = any>(url: string, data?: any) => {
  return request<T>({
    url,
    method: 'PUT',
    data
  })
}

request.delete = <T = any>(url: string, params?: any) => {
  return request<T>({
    url,
    method: 'DELETE',
    data: params
  })
}

export default request
```

### 6. 路由/页面映射转换

根据源项目的路由配置生成 `pages.json`：

- **React Router** → 分析 `<Route>` 组件
- **Vue Router** → 分析路由配置
- **Next.js** → 分析 `pages/` 或 `app/` 目录结构
- **Nuxt.js** → 分析 `pages/` 目录结构

对于每个路由，在 `pages.json` 中创建对应的页面配置。

### 7. 标签映射表

将 HTML 标签映射为 UniApp 组件：

| HTML | UniApp |
|------|--------|
| `<div>` | `<view>` |
| `<span>`, `<p>` | `<text>` |
| `<img>` | `<image>` |
| `<a>` | `<navigator>` |
| `<input>` | `<input>` |
| `<button>` | `<button>` |
| `<ul>/<ol>` | `<view>` |
| `<li>` | `<view>` |
| `<form>` | `<form>` |
| `<label>` | `<label>` |
| `<textarea>` | `<textarea>` |
| `<select>` | `<picker>` |
| `<option>` | 配合 picker 使用 |
| `<iframe>` | `<web-view>` |
| `<canvas>` | `<canvas>` |

### 8. 生命周期映射

| React/Vue2 | Vue3 UniApp |
|------------|-------------|
| `componentDidMount` / `mounted` | `onMounted` |
| `componentWillUnmount` / `destroyed` | `onUnmounted` |
| `useEffect` | `watch`, `watchEffect` |
| `useState` | `ref`, `reactive` |
| `computed` | `computed` |

UniApp 特有生命周期（从 `@dcloudio/uni-app` 导入）：

- `onLoad` - 页面加载
- `onShow` - 页面显示
- `onReady` - 页面初次渲染完成
- `onHide` - 页面隐藏
- `onUnload` - 页面卸载
- `onPullDownRefresh` - 下拉刷新
- `onReachBottom` - 上拉加载
- `onShareAppMessage` - 分享

## 执行指令

当用户使用此 skill 时，按照以下步骤执行：

1. **读取源项目**：分析用户指定的源项目目录结构
2. **创建输出目录**：在指定位置创建 UniApp 项目结构
3. **转换代码**：
   - 将组件文件从源框架转换为 Vue3 + TypeScript
   - 将 CSS/LESS/SCSS 转换为统一使用 SCSS
   - 将 HTTP 请求替换为封装好的 request 工具
   - 将 HTML 标签替换为 UniApp 组件
4. **生成配置文件**：创建 pages.json、manifest.json 等核心配置
5. **验证输出**：检查生成的项目结构是否完整

## 注意事项

1. **限制说明**：
   - 部分复杂的第三方库可能无法在小程序环境运行，需要替换为 UniApp 生态的替代方案
   - DOM 操作代码需要重写（小程序不支持直接操作 DOM）
   - 浏览器专属 API（如 localStorage）需要替换为 UniApp 的跨平台 API

2. **样式注意**：
   - 使用 rpx 作为响应式单位（1rpx = 0.5px）
   - 避免使用 * 选择器
   - 部分 CSS 属性在小程序中不支持

3. **TypeScript**：
   - 所有 `.js` 文件转换为 `.ts`
   - 添加类型定义
   - 使用泛型封装请求
4. 不要自我创作，完全保留当前布局结构与样式
