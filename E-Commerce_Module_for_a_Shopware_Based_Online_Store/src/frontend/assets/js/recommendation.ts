export interface Recommendation {
  id: number;
  productName: string;
  price: number;
}

export async function fetchRecommendations(userId: number): Promise<Recommendation[]> {
  // TODO: Implement API call to backend
  return [];
}
