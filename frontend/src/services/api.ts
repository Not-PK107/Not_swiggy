import axios from 'axios';
import type {
  User,
  Category,
  Restaurant,
  MenuItem,
  LoginRequest,
  RegisterRequest,
  AuthResponse,
} from '../types';

const api = axios.create({
  baseURL: 'http://localhost:8000',
  headers: {
    'Content-Type': 'application/json',
  },
});

api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

export const authAPI = {
  register: (data: RegisterRequest): Promise<AuthResponse> =>
    api.post('/auth/register', data).then(res => res.data),
  login: (data: LoginRequest): Promise<AuthResponse> =>
    api.post('/auth/login', data).then(res => res.data),
  getMe: (): Promise<User> =>
    api.get('/auth/me').then(res => res.data),
};

export const restaurantAPI = {
  getRestaurants: (params?: { skip?: number; limit?: number; cuisine?: string; search?: string }): Promise<Restaurant[]> =>
    api.get('/restaurants', { params }).then(res => res.data),
  getRestaurant: (id: number): Promise<Restaurant> =>
    api.get(`/restaurants/${id}`).then(res => res.data),
  searchRestaurants: (q: string): Promise<Restaurant[]> =>
    api.get('/restaurants/search', { params: { q } }).then(res => res.data),
};

export const categoryAPI = {
  getCategories: (): Promise<Category[]> =>
    api.get('/categories').then(res => res.data),
};

export const menuAPI = {
  getMenuByRestaurant: (restaurantId: number, params?: { categoryId?: number; isVeg?: boolean }): Promise<MenuItem[]> =>
    api.get(`/menu/${restaurantId}`, { params }).then(res => res.data),
};

export interface OrderItemRequest {
  menu_item_id: number;
  quantity: number;
}

export interface OrderRequest {
  restaurant_id: number;
  delivery_address: string;
  order_items: OrderItemRequest[];
}

// Add Order type if not already in types
export interface OrderItem {
  id: number;
  order_id: number;
  menu_item_id: number;
  quantity: number;
  price: number;
  created_at: string;
}

export interface Order {
  id: number;
  user_id: number;
  restaurant_id: number;
  total_amount: number;
  status: string;
  delivery_address: string;
  created_at: string;
  updated_at: string | null;
  order_items: OrderItem[];
}

export const orderAPI = {
  createOrder: (data: OrderRequest): Promise<Order> =>
    api.post('/orders', data).then(res => res.data),
  getOrders: (): Promise<Order[]> =>
    api.get('/orders').then(res => res.data),
  getOrder: (id: number): Promise<Order> =>
    api.get(`/orders/${id}`).then(res => res.data),
};

export default api;
