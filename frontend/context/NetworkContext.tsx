"use client";

import React, { createContext, useContext, useState, useEffect, useCallback } from "react";
import { useQueryClient } from "@tanstack/react-query";
import { fetchNetworkInfo, NetworkInfo, NetworkInterface, setCachedHostIp } from "@/lib/api";

interface NetworkContextValue {
  hostIp: string;
  interfaceType: string;
  interfaceName: string;
  interfaces: NetworkInterface[];
  isRefreshing: boolean;
  refreshNetwork: () => Promise<void>;
}

const NetworkContext = createContext<NetworkContextValue>({
  hostIp: "localhost",
  interfaceType: "Detecting",
  interfaceName: "",
  interfaces: [],
  isRefreshing: false,
  refreshNetwork: async () => {},
});

export function NetworkProvider({ children }: { children: React.ReactNode }) {
  const queryClient = useQueryClient();
  const [hostIp, setHostIp] = useState<string>(() =>
    typeof window !== "undefined" ? window.location.hostname || "localhost" : "localhost"
  );
  const [interfaceType, setInterfaceType] = useState<string>("Detecting");
  const [interfaceName, setInterfaceName] = useState<string>("");
  const [interfaces, setInterfaces] = useState<NetworkInterface[]>([]);
  const [isRefreshing, setIsRefreshing] = useState<boolean>(false);

  const refreshNetwork = useCallback(async () => {
    setIsRefreshing(true);
    try {
      const info: NetworkInfo = await fetchNetworkInfo();
      const resolved = info.advertised_host || info.primary_ip;
      if (resolved) {
        setHostIp(resolved);
        setCachedHostIp(resolved);
      }
      setInterfaceType(info.interface_type || "Network");
      setInterfaceName(info.interface_name || "");
      setInterfaces(Array.isArray(info.interfaces) ? info.interfaces : []);

      // Re-fetch camera URLs across React Query subscribers
      await queryClient.invalidateQueries({ queryKey: ["cameras"] });

      if (typeof window !== "undefined") {
        window.dispatchEvent(new CustomEvent("streamlab:network-refreshed", { detail: info }));
      }
    } catch (err) {
      console.warn("Failed to detect host network IP:", err);
      const fallback = typeof window !== "undefined" ? window.location.hostname || "localhost" : "localhost";
      setHostIp(fallback);
      setInterfaceType("Host");
    } finally {
      setIsRefreshing(false);
    }
  }, [queryClient]);

  useEffect(() => {
    refreshNetwork();
  }, [refreshNetwork]);

  return (
    <NetworkContext.Provider
      value={{
        hostIp,
        interfaceType,
        interfaceName,
        interfaces,
        isRefreshing,
        refreshNetwork,
      }}
    >
      {children}
    </NetworkContext.Provider>
  );
}

export function useNetwork() {
  return useContext(NetworkContext);
}
