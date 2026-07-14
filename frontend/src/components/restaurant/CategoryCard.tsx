import type { Category } from '../../types';

interface CategoryCardProps {
  category: Category;
}

const CategoryCard = ({ category }: CategoryCardProps) => {
  return (
    <div className="group cursor-pointer">
      <div className="relative h-28 w-28 rounded-full overflow-hidden shadow-sm group-hover:shadow-md transition-all duration-300 ring-2 ring-transparent group-hover:ring-orange-200">
        <img
          src={category.imageUrl || 'https://images.unsplash.com/photo-1490645935967-10de6ba170ca?w=200&h=200&fit=crop'}
          alt={category.name}
          className="w-full h-full object-cover"
        />
      </div>
      <p className="text-center mt-2 font-medium text-gray-700 group-hover:text-orange-500 transition-colors">
        {category.name}
      </p>
    </div>
  );
};

export default CategoryCard;
