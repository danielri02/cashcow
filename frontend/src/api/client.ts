
import axios from 'axios'

const apiClient = axios.create({
    //baseURL: VITE_API_BASE_URL || "http://localhost:8000"
    //baseURL: "http://localhost:8000"
    baseURL: "https://agkkt6rk22sfw6kx5dm34mdvxe0ahnvo.lambda-url.us-east-2.on.aws/"
})

apiClient.interceptors.request.use((config) => {
    const token = localStorage.getItem("cashcowToken")
    if (token) {
        config.headers.Authorization = `Bearer ${token}`
    }
    return config
})

export default apiClient