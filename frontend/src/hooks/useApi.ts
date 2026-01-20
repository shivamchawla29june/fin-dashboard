import { useCallback } from "react";
import apiService from "@/services/api";

// Simple API hook that provides methods for making API calls
export function useApi() {
  const get = useCallback(async <T>(url: string) => {
    try {
      const response = await apiService.get<T>(url);
      return response.data;
    } catch (error) {
      throw error;
    }
  }, []);

  const post = useCallback(async <T>(url: string, data?: any) => {
    try {
      const response = await apiService.post<T>(url, data);
      return response.data;
    } catch (error) {
      throw error;
    }
  }, []);

  const put = useCallback(async <T>(url: string, data?: any) => {
    try {
      const response = await apiService.put<T>(url, data);
      return response.data;
    } catch (error) {
      throw error;
    }
  }, []);

  const patch = useCallback(async <T>(url: string, data?: any) => {
    try {
      const response = await apiService.patch<T>(url, data);
      return response.data;
    } catch (error) {
      throw error;
    }
  }, []);

  const del = useCallback(async <T>(url: string) => {
    try {
      const response = await apiService.delete<T>(url);
      return response.data;
    } catch (error) {
      throw error;
    }
  }, []);

  return {
    get,
    post,
    put,
    patch,
    delete: del,
  };
}
