import { useQuery } from '@tanstack/react-query';
import { Clock, IndianRupee, Package, ChefHat, Bike, CheckCircle } from 'lucide-react';
import Navbar from '../components/layout/Navbar';
import { orderAPI, type Order as OrderType } from '../services/api';

const getStatusIcon = (status: string) => {
  switch (status) {
    case 'pending':
      return <Clock className="h-5 w-5 text-yellow-500" />;
    case 'confirmed':
      return <Package className="h-5 w-5 text-blue-500" />;
    case 'preparing':
      return <ChefHat className="h-5 w-5 text-orange-500" />;
    case 'on_the_way':
      return <Bike className="h-5 w-5 text-indigo-500" />;
    case 'delivered':
      return <CheckCircle className="h-5 w-5 text-green-500" />;
    default:
      return <Clock className="h-5 w-5 text-gray-500" />;
  }
};

const getStatusText = (status: string) => {
  switch (status) {
    case 'pending':
      return 'Pending';
    case 'confirmed':
      return 'Confirmed';
    case 'preparing':
      return 'Preparing';
    case 'on_the_way':
      return 'On the Way';
    case 'delivered':
      return 'Delivered';
    case 'cancelled':
      return 'Cancelled';
    default:
      return status;
  }
};

const Orders = () => {
  const { data: orders, isLoading } = useQuery({
    queryKey: ['orders'],
    queryFn: orderAPI.getOrders,
  });

  return (
    <div className="min-h-screen bg-gray-50">
      <Navbar />
      <div className="pt-24 max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 pb-12">
        <h1 className="text-3xl font-bold text-gray-900 mb-8">Your Orders</h1>

        {isLoading ? (
          <div className="flex items-center justify-center py-12">
            <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-orange-500"></div>
          </div>
        ) : orders?.length === 0 ? (
          <div className="bg-white rounded-2xl shadow-sm p-8 text-center">
            <p className="text-gray-500 text-lg">No orders yet</p>
          </div>
        ) : (
          <div className="space-y-6">
            {orders?.map((order: OrderType) => (
              <div key={order.id} className="bg-white rounded-2xl shadow-sm p-6">
                <div className="flex items-center justify-between mb-4">
                  <div className="flex items-center gap-3">
                    {getStatusIcon(order.status)}
                    <div>
                      <span className="font-semibold text-gray-900">Order #{order.id}</span>
                      <span className="ml-3 text-sm text-gray-500">
                        {new Date(order.created_at).toLocaleString()}
                      </span>
                    </div>
                  </div>
                  <span className="font-medium text-gray-700">
                    {getStatusText(order.status)}
                  </span>
                </div>

                <div className="border-t border-gray-100 pt-4">
                  <div className="space-y-2 mb-4">
                    {order.order_items.map((item) => (
                      <div key={item.id} className="flex items-center justify-between text-sm">
                        <span className="text-gray-700">
                          Item #{item.menu_item_id} x{item.quantity}
                        </span>
                        <span className="font-medium text-gray-900">
                          <IndianRupee className="h-3 w-3 inline" />
                          {item.price}
                        </span>
                      </div>
                    ))}
                  </div>

                  <div className="flex items-center justify-between border-t border-gray-100 pt-4">
                    <span className="text-gray-600 text-sm">
                      Deliver to: {order.delivery_address}
                    </span>
                    <span className="text-lg font-bold text-gray-900">
                      <IndianRupee className="h-4 w-4 inline" />
                      {order.total_amount}
                    </span>
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default Orders;
