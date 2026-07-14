export interface User {
  id: number;
  email: string;
  fullName: string;
  isActive: boolean;
  createdAt: string;
}

export interface Category {
  id: number;
  name: string;
  imageUrl: string | null;
  createdAt: string;
}

export interface Restaurant {
  id: number;
  name: string;
  description: string | null;
  cuisine: string;
  imageUrl: string | null;
  rating: number;
  deliveryTime: string;
  priceForTwo: number;
  location: string | null;
  isActive: number;
  createdAt: string;
}

export interface MenuItem {
  id: number;
  restaurantId: number;
  categoryId: number;
  name: string;
  description: string | null;
  price: number;
  imageUrl: string | null;
  isVeg: boolean;
  isAvailable: boolean;
  createdAt: string;
}

export interface LoginRequest {
  email: string;
  password: string;
}

export interface RegisterRequest {
  email: string;
  fullName: string;
  password: string;
}

export interface AuthResponse {
  accessToken: string;
  tokenType: string;
}
