import { useParams } from 'react-router-dom';
import { useQuery } from '@tanstack/react-query';
import { restaurantAPI, menuAPI } from '../services/api';
import Navbar from '../components/layout/Navbar';
import MenuItem from '../components/menu/MenuItem';
import { Star, Clock, IndianRupee, MapPin, ChevronLeft } from 'lucide-react';

const RestaurantDetail = () => {
  const { id } = useParams<{ id: string }>();
  const restaurantId = Number(id);

  const { data: restaurant } = useQuery({
    queryKey: ['restaurant', restaurantId],
    queryFn: () => restaurantAPI.getRestaurant(restaurantId),
    enabled: !!restaurantId,
  });

  const { data: menuItems } = useQuery({
    queryKey: ['menu', restaurantId],
    queryFn: () => menuAPI.getMenuByRestaurant(restaurantId),
    enabled: !!restaurantId,
  });

  if (!restaurant) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <p className="text-gray-500">Loading...</p>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <Navbar />

      {/* Banner */}
      <div className="relative h-64 md:h-80">
        <img
          src={restaurant.imageUrl || 'https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=1200&h=400&fit=crop'}
          alt={restaurant.name}
          className="w-full h-full object-cover"
        />
        <div className="absolute inset-0 bg-gradient-to-t from-black/60 to-transparent"></div>
        <button
          onClick={() => window.history.back()}
          className="absolute top-24 left-4 md:left-8 flex items-center gap-2 bg-white/90 px-3 py-2 rounded-full shadow-md hover:bg-white transition-colors"
        >
          <ChevronLeft className="h-5 w-5" />
          <span className="font-medium">Back</span>
        </button>
      </div>

      {/* Content */}
      <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 -mt-16 relative z-10">
        {/* Restaurant Info Card */}
        <div className="bg-white rounded-2xl shadow-lg p-6 mb-8">
          <h1 className="text-3xl font-bold text-gray-900">{restaurant.name}</h1>
          <p className="text-gray-500 mt-1">{restaurant.cuisine}</p>
          <div className="flex flex-wrap items-center gap-6 mt-4 text-sm text-gray-600">
            <div className="flex items-center gap-1">
              <Star className="h-4 w-4 text-yellow-400 fill-yellow-400" />
              <span className="font-semibold">{restaurant.rating}</span>
            </div>
            <div className="flex items-center gap-1">
              <Clock className="h-4 w-4" />
              <span>{restaurant.deliveryTime}</span>
            </div>
            <div className="flex items-center gap-1">
              <IndianRupee className="h-4 w-4" />
              <span>₹{restaurant.priceForTwo} for two</span>
            </div>
            {restaurant.location && (
              <div className="flex items-center gap-1">
                <MapPin className="h-4 w-4" />
                <span>{restaurant.location}</span>
              </div>
            )}
          </div>
          {restaurant.description && (
            <p className="text-gray-600 mt-4">{restaurant.description}</p>
          )}
        </div>

        {/* Menu */}
        <div className="space-y-4">
          <h2 className="text-2xl font-bold text-gray-900">Menu</h2>
          {menuItems?.length === 0 ? (
            <div className="text-center py-12 bg-white rounded-xl">
              <p className="text-gray-500">No menu items available</p>
            </div>
          ) : (
            <div className="space-y-4">
              {menuItems?.map((item) => (
                <MenuItem key={item.id} item={item} />
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default RestaurantDetail;
