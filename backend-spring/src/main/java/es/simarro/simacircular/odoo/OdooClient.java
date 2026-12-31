package es.simarro.simacircular.odoo;

import java.util.List;
import java.util.Map;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.core.ParameterizedTypeReference;
import org.springframework.http.MediaType;
import org.springframework.stereotype.Component;
import org.springframework.web.client.RestClient;

/** Cliente de la API JSON-2 de Odoo 19. */
@Component
public class OdooClient {
    private final RestClient http;

    public OdooClient(@Value("${odoo.url}") String url, @Value("${odoo.db}") String db,
                      @Value("${odoo.api-key}") String apiKey) {
        this.http = RestClient.builder()
                .baseUrl(url + "/json/2")
                .defaultHeader("Authorization", "bearer " + apiKey)
                .defaultHeader("X-Odoo-Database", db)
                .build();
    }

    public List<Map<String, Object>> searchRead(String model, List<?> domain,
                                                List<String> fields, int offset, int limit) {
        return http.post().uri("/{model}/search_read", model)
                .contentType(MediaType.APPLICATION_JSON)
                .body(Map.of("domain", domain, "fields", fields, "offset", offset, "limit", limit))
                .retrieve()
                .body(new ParameterizedTypeReference<List<Map<String, Object>>>() {});
    }
}
