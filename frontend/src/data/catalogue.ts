export type Category = 'Laptops' | 'Desktops' | 'Tablets' | 'Phones' | 'Accessories' | 'Monitors';

export interface Product {
  id: string;
  title: string;
  description: string;
  category: Category;
  priceInr: number;
  stock: number;
  version: number;
  imageUrl: string;
  seller: string;
  location: string;
  condition: 'New' | 'Used' | 'Refurbished';
  rating: number;
  reviews: number;
}

export interface SearchQuery {
  text: string;
  category: 'All' | Category;
  maxPriceInr: number;
  inStockOnly: boolean;
}

const IMG = {
  laptop1: 'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?auto=format&fit=crop&w=900&q=80',
  laptop2: 'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?auto=format&fit=crop&w=900&q=80',
  laptop3: 'https://images.unsplash.com/photo-1525547719571-a2d4ac8945e2?auto=format&fit=crop&w=900&q=80',
  laptop4: 'https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?auto=format&fit=crop&w=900&q=80',
  laptop5: 'https://images.unsplash.com/photo-1603302576837-37561b2e2302?auto=format&fit=crop&w=900&q=80',
  laptop6: 'https://images.unsplash.com/photo-1593642702821-c8da6771f0c6?auto=format&fit=crop&w=900&q=80',
  laptop7: 'https://images.unsplash.com/photo-1484788984921-03950022c9ef?auto=format&fit=crop&w=900&q=80',
  laptop8: 'https://images.unsplash.com/photo-1611186871348-b1ce696e52c9?auto=format&fit=crop&w=900&q=80',
  desktop1: 'https://images.unsplash.com/photo-1593640408182-31c70c8268f5?auto=format&fit=crop&w=900&q=80',
  desktop2: 'https://images.unsplash.com/photo-1587831990711-23ca6441447b?auto=format&fit=crop&w=900&q=80',
  tablet1: 'https://images.unsplash.com/photo-1544244015-0df4b3ffc6b0?auto=format&fit=crop&w=900&q=80',
  phone1: 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?auto=format&fit=crop&w=900&q=80',
  phone2: 'https://images.unsplash.com/photo-1592899677977-9c10ca588bbd?auto=format&fit=crop&w=900&q=80',
  monitor1: 'https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?auto=format&fit=crop&w=900&q=80',
  accessory1: 'https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?auto=format&fit=crop&w=900&q=80',
  accessory2: 'https://images.unsplash.com/photo-1583394838336-acd977736f90?auto=format&fit=crop&w=900&q=80',
};

export const FIXTURE_20: Product[] = [
  { id:'P01', title:'SwiftBook Air 13', description:'Lightweight laptop for programming with 16GB RAM and 512GB SSD. Ideal for developers who need portability and performance.', category:'Laptops', priceInr:58990, stock:7, version:1, imageUrl:IMG.laptop1, seller:'TechNova', location:'Bengaluru', condition:'New', rating:4.7, reviews:128 },
  { id:'P02', title:'ProBook Studio 15', description:'Powerful laptop for video editing and software development with dedicated graphics and color-accurate display.', category:'Laptops', priceInr:79990, stock:4, version:1, imageUrl:IMG.laptop2, seller:'ComputeHub', location:'Hyderabad', condition:'New', rating:4.6, reviews:84 },
  { id:'P03', title:'BudgetBook 14', description:'Entry level laptop for students and office work. Reliable performance for everyday tasks and online classes.', category:'Laptops', priceInr:34990, stock:12, version:1, imageUrl:IMG.laptop3, seller:'ValueMart', location:'Chennai', condition:'New', rating:4.2, reviews:256 },
  { id:'P04', title:'UltraSlim Notebook 13', description:'Thin lightweight laptop for coding travel and programming. Premium aluminum build with all-day battery.', category:'Laptops', priceInr:54990, stock:0, version:1, imageUrl:IMG.laptop4, seller:'UrbanTech', location:'Mumbai', condition:'New', rating:4.5, reviews:67 },
  { id:'P05', title:'GameForge 16', description:'High performance gaming laptop with RTX graphics, high refresh display, and advanced cooling.', category:'Laptops', priceInr:119990, stock:3, version:1, imageUrl:IMG.laptop5, seller:'GameZone', location:'Pune', condition:'New', rating:4.8, reviews:193 },
  { id:'P06', title:'WorkMate Desktop', description:'Compact desktop computer for office productivity with quiet operation and easy upgrades.', category:'Desktops', priceInr:45990, stock:9, version:1, imageUrl:IMG.desktop1, seller:'OfficePro', location:'Delhi', condition:'New', rating:4.3, reviews:52 },
  { id:'P07', title:'TravelLite 14', description:'Lightweight laptop for programming with long battery life, fast charging, and a bright 14-inch display.', category:'Laptops', priceInr:59990, stock:5, version:1, imageUrl:IMG.laptop6, seller:'TechNova', location:'Bengaluru', condition:'New', rating:4.6, reviews:91 },
  { id:'P08', title:'CodePad Pro 13', description:'Portable laptop for developers with Linux support, comfortable keyboard, and fast NVMe storage.', category:'Laptops', priceInr:62990, stock:6, version:1, imageUrl:IMG.laptop7, seller:'DevStore', location:'Kochi', condition:'New', rating:4.4, reviews:73 },
  { id:'P09', title:'ZenBook Lite 14', description:'Lightweight ultrabook for programming and business travel with premium finish and strong performance.', category:'Laptops', priceInr:57990, stock:8, version:1, imageUrl:IMG.laptop8, seller:'ZenElectronics', location:'Ahmedabad', condition:'New', rating:4.7, reviews:149 },
  { id:'P10', title:'OfficeBasic Laptop 15', description:'Affordable laptop for spreadsheets and browsing. Great value for home and small office use.', category:'Laptops', priceInr:29990, stock:10, version:1, imageUrl:IMG.laptop3, seller:'ValueMart', location:'Chennai', condition:'New', rating:4.1, reviews:310 },
  { id:'P11', title:'CreatorBook 16', description:'Large screen laptop for designers and programmers with high-resolution display and powerful CPU.', category:'Laptops', priceInr:94990, stock:2, version:1, imageUrl:IMG.laptop2, seller:'CreateSpace', location:'Mumbai', condition:'New', rating:4.8, reviews:64 },
  { id:'P12', title:'MiniPC Cube', description:'Small form factor desktop for home office. Quiet, energy-efficient, and easy to place anywhere.', category:'Desktops', priceInr:28990, stock:15, version:1, imageUrl:IMG.desktop2, seller:'OfficePro', location:'Delhi', condition:'New', rating:4.0, reviews:38 },
  { id:'P13', title:'FeatherPro 13', description:'Lightweight laptop for programming students with fast SSD, backlit keyboard, and solid build quality.', category:'Laptops', priceInr:49990, stock:11, version:1, imageUrl:IMG.laptop1, seller:'CampusTech', location:'Hyderabad', condition:'New', rating:4.5, reviews:177 },
  { id:'P14', title:'DataStation Tower', description:'Desktop workstation for data analysis, machine learning experiments, and heavy multitasking.', category:'Desktops', priceInr:89990, stock:1, version:1, imageUrl:IMG.desktop1, seller:'ComputeHub', location:'Bengaluru', condition:'New', rating:4.6, reviews:29 },
  { id:'P15', title:'CampusBook 14', description:'Reliable laptop for college assignments and coding with comfortable keyboard and durable chassis.', category:'Laptops', priceInr:41990, stock:0, version:1, imageUrl:IMG.laptop4, seller:'CampusTech', location:'Hyderabad', condition:'New', rating:4.3, reviews:205 },
  { id:'P16', title:'CloudBook Air 13', description:'Lightweight laptop for programming and cloud development with fast Wi-Fi and excellent battery life.', category:'Laptops', priceInr:55990, stock:6, version:1, imageUrl:IMG.laptop6, seller:'CloudGear', location:'Pune', condition:'New', rating:4.6, reviews:112 },
  { id:'P17', title:'PixelTab 11', description:'Tablet for media consumption and note taking with vibrant display and stylus support.', category:'Tablets', priceInr:24990, stock:20, version:1, imageUrl:IMG.tablet1, seller:'MobileWorld', location:'Chennai', condition:'New', rating:4.4, reviews:88 },
  { id:'P18', title:'PowerLite 15', description:'Lightweight laptop for programming with Ryzen processor, 16GB RAM, and responsive performance.', category:'Laptops', priceInr:52990, stock:4, version:1, imageUrl:IMG.laptop7, seller:'TechNova', location:'Bengaluru', condition:'New', rating:4.5, reviews:96 },
  { id:'P19', title:'ExecutiveBook 14', description:'Premium business laptop with security features, fingerprint reader, and enterprise-grade build.', category:'Laptops', priceInr:88990, stock:3, version:1, imageUrl:IMG.laptop8, seller:'BizTech', location:'Delhi', condition:'New', rating:4.7, reviews:58 },
  { id:'P20', title:'StudyBook Go 13', description:'Budget lightweight laptop for programming beginners with essential features and solid battery.', category:'Laptops', priceInr:39990, stock:14, version:1, imageUrl:IMG.laptop3, seller:'ValueMart', location:'Chennai', condition:'New', rating:4.2, reviews:264 },
];

function mulberry32(seed: number) {
  return function () {
    let t = seed += 0x6D2B79F5;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

const CATEGORY_IMAGES: Record<Category, string[]> = {
  Laptops: [IMG.laptop1, IMG.laptop2, IMG.laptop3, IMG.laptop4, IMG.laptop5, IMG.laptop6, IMG.laptop7, IMG.laptop8],
  Desktops: [IMG.desktop1, IMG.desktop2],
  Tablets: [IMG.tablet1],
  Phones: [IMG.phone1, IMG.phone2],
  Accessories: [IMG.accessory1, IMG.accessory2],
  Monitors: [IMG.monitor1],
};

const SELLERS = ['TechNova','ValueMart','ComputeHub','UrbanTech','CloudGear','CampusTech','DevStore','ZenElectronics','OfficePro','BizTech'];
const LOCATIONS = ['Bengaluru','Hyderabad','Chennai','Mumbai','Pune','Delhi','Kochi','Ahmedabad','Jaipur','Kolkata'];
const ADJECTIVES = ['Lightweight','Performance','Budget','Premium','Compact','Everyday','Pro','Smart','Ultra','Essential'];
const PURPOSES = ['programming','gaming','business','students','design','office work','content creation','travel','home use','coding bootcamps'];

export function generateCatalogue(total: number): Product[] {
  if (total <= FIXTURE_20.length) return FIXTURE_20.slice(0, total);
  const rnd = mulberry32(42);
  const categories: Category[] = ['Laptops','Desktops','Tablets','Phones','Accessories','Monitors'];
  const out: Product[] = [...FIXTURE_20];
  for (let i = FIXTURE_20.length + 1; i <= total; i++) {
    const category = categories[Math.floor(rnd() * categories.length)];
    const adj = ADJECTIVES[Math.floor(rnd() * ADJECTIVES.length)];
    const purpose = PURPOSES[Math.floor(rnd() * PURPOSES.length)];
    const priceBase: Record<Category, [number, number]> = {
      Laptops: [25000, 140000], Desktops: [22000, 120000], Tablets: [12000, 80000],
      Phones: [8000, 90000], Accessories: [500, 15000], Monitors: [8000, 60000],
    };
    const [lo, hi] = priceBase[category];
    const priceInr = Math.round((lo + rnd() * (hi - lo)) / 10) * 10;
    const stock = [0,0,1,2,3,4,5,6,8,10,12,15,20][Math.floor(rnd() * 13)];
    const imgs = CATEGORY_IMAGES[category];
    const imageUrl = imgs[Math.floor(rnd() * imgs.length)];
    const singular = category.endsWith('s') ? category.slice(0, -1) : category;
    out.push({
      id: `P${String(i).padStart(4,'0')}`,
      title: `${adj} ${singular} ${i}`,
      description: `${adj} ${singular.toLowerCase()} for ${purpose} with modern features, dependable build quality, and great value.`,
      category,
      priceInr,
      stock,
      version: 1,
      imageUrl,
      seller: SELLERS[Math.floor(rnd() * SELLERS.length)],
      location: LOCATIONS[Math.floor(rnd() * LOCATIONS.length)],
      condition: rnd() > 0.88 ? 'Used' : rnd() > 0.96 ? 'Refurbished' : 'New',
      rating: Math.round((3.6 + rnd() * 1.3) * 10) / 10,
      reviews: Math.floor(rnd() * 350),
    });
  }
  return out;
}

export const DEFAULT_CATALOGUE = generateCatalogue(1000);
