import { Plus, Minus, IndianRupee } from 'lucide-react';
import { useCart } from '../../context/CartContext';
import type { MenuItem as MenuItemType } from '../../types';

interface MenuItemProps {
  item: MenuItemType;
}

const MenuItem = ({ item }: MenuItemProps) => {
  const { cart, updateQuantity } = useCart();
  const cartItem = cart.find(i => i.item.id === item.id);
  const quantity = cartItem?.quantity || 0;

  return (
    <div className="flex items-center gap-4 p-4 bg-white rounded-xl shadow-sm hover:shadow-md transition-shadow">
      <div className="relative h-24 w-32 flex-shrink-0 overflow-hidden rounded-lg">
        <img
          src={item.imageUrl || 'https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=200&h=150&fit=crop'}
          alt={item.name}
          className="w-full h-full object-cover"
        />
        <div className={`absolute top-2 left-2 w-3 h-3 rounded-full border-2 border-white ${item.isVeg ? 'bg-green-500' : 'bg-red-500'}`}></div>
      </div>

      <div className="flex-1">
        <h3 className="font-bold text-gray-900">{item.name}</h3>
        {item.description && <p className="text-sm text-gray-500 mt-1 line-clamp-2">{item.description}</p>}
        <div className="flex items-center gap-1 mt-2 text-gray-900 font-semibold">
          <IndianRupee className="h-4 w-4" />
          <span>{item.price}</span>
        </div>
      </div>

      <div className="flex flex-col items-center gap-2">
        {quantity === 0 ? (
          <button
            onClick={() => updateQuantity(item.id, 1)}
            className="px-6 py-2 border border-orange-500 text-orange-500 font-semibold rounded-lg hover:bg-orange-50 transition-colors"
          >
            ADD
          </button>
        ) : (
          <div className="flex items-center gap-2 px-3 py-2 border border-orange-500 rounded-lg">
            <button
              onClick={() => updateQuantity(item.id, quantity - 1)}
              className="w-6 h-6 flex items-center justify-center text-orange-500 hover:bg-orange-50 rounded-full"
            >
              <Minus className="h-4 w-4" />
            </button>
            <span className="font-semibold text-orange-500 w-6 text-center">{quantity}</span>
            <button
              onClick={() => updateQuantity(item.id, quantity + 1)}
              className="w-6 h-6 flex items-center justify-center text-orange-500 hover:bg-orange-50 rounded-full"
            >
              <Plus className="h-4 w-4" />
            </button>
          </div>
        )}
      </div>
    </div>
  );
};

export default MenuItem;
