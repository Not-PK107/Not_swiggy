import { Link } from 'react-router-dom';
import { Plus, Minus, IndianRupee, Trash2 } from 'lucide-react';
import Navbar from '../components/layout/Navbar';
import { useCart } from '../context/CartContext';

const Cart = () => {
  const { cart, updateQuantity, removeFromCart, total, clearCart } = useCart();

  if (cart.length === 0) {
    return (
      <div className="min-h-screen bg-gray-50">
        <Navbar />
        <div className="pt-24 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <h1 className="text-3xl font-bold text-gray-900 mb-8">Your Cart</h1>
          <div className="bg-white rounded-2xl shadow-sm p-8 text-center">
            <p className="text-gray-500 text-lg">Your cart is empty</p>
            <Link
              to="/restaurants"
              className="inline-block mt-4 px-6 py-2 bg-orange-500 text-white font-semibold rounded-lg hover:bg-orange-600 transition-colors"
            >
              Browse Restaurants
            </Link>
          </div>
        </div>
      </div>
    );
  }

  const restaurantId = cart[0].item.restaurantId;

  return (
    <div className="min-h-screen bg-gray-50">
      <Navbar />
      <div className="pt-24 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pb-12">
        <div className="flex items-center justify-between mb-8">
          <h1 className="text-3xl font-bold text-gray-900">Your Cart</h1>
          <button
            onClick={clearCart}
            className="flex items-center gap-2 text-red-500 hover:text-red-600 font-medium"
          >
            <Trash2 className="h-4 w-4" />
            Clear Cart
          </button>
        </div>

        <div className="grid lg:grid-cols-3 gap-8">
          <div className="lg:col-span-2 space-y-4">
            {cart.map(({ item, quantity }) => (
              <div key={item.id} className="flex items-center gap-4 p-4 bg-white rounded-xl shadow-sm">
                <img
                  src={item.imageUrl || 'https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=200&h=150&fit=crop'}
                  alt={item.name}
                  className="h-20 w-28 object-cover rounded-lg"
                />
                <div className="flex-1">
                  <h3 className="font-semibold text-gray-900">{item.name}</h3>
                  <p className="text-sm text-gray-500">
                    <IndianRupee className="h-3 w-3 inline" />
                    {item.price} each
                  </p>
                </div>
                <div className="flex items-center gap-2 px-3 py-2 border border-gray-200 rounded-lg">
                  <button
                    onClick={() => updateQuantity(item.id, quantity - 1)}
                    className="w-6 h-6 flex items-center justify-center text-gray-600 hover:text-orange-500"
                  >
                    <Minus className="h-4 w-4" />
                  </button>
                  <span className="font-semibold text-gray-900 w-6 text-center">{quantity}</span>
                  <button
                    onClick={() => updateQuantity(item.id, quantity + 1)}
                    className="w-6 h-6 flex items-center justify-center text-gray-600 hover:text-orange-500"
                  >
                    <Plus className="h-4 w-4" />
                  </button>
                </div>
                <div className="text-right">
                  <p className="font-bold text-gray-900">
                    <IndianRupee className="h-4 w-4 inline" />
                    {item.price * quantity}
                  </p>
                </div>
              </div>
            ))}
          </div>

          <div className="lg:col-span-1">
            <div className="bg-white rounded-2xl shadow-sm p-6 sticky top-24">
              <h2 className="text-xl font-bold text-gray-900 mb-4">Order Summary</h2>
              <div className="flex items-center justify-between py-2 border-b border-gray-100">
                <span className="text-gray-600">Subtotal</span>
                <span className="font-semibold text-gray-900">
                  <IndianRupee className="h-4 w-4 inline" />
                  {total}
                </span>
              </div>
              <div className="flex items-center justify-between py-2 border-b border-gray-100">
                <span className="text-gray-600">Delivery Fee</span>
                <span className="font-semibold text-gray-900">Free</span>
              </div>
              <div className="flex items-center justify-between py-4">
                <span className="text-lg font-bold text-gray-900">Total</span>
                <span className="text-lg font-bold text-orange-500">
                  <IndianRupee className="h-5 w-5 inline" />
                  {total}
                </span>
              </div>
              <Link
                to={`/checkout?restaurantId=${restaurantId}`}
                className="block w-full py-3 bg-orange-500 text-white font-semibold text-center rounded-lg hover:bg-orange-600 transition-colors"
              >
                Proceed to Checkout
              </Link>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Cart;
