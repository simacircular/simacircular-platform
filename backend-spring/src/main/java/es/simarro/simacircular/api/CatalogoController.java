package es.simarro.simacircular.api;

import es.simarro.simacircular.odoo.OdooClient;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.server.ResponseStatusException;

@RestController
@RequestMapping("/api/v1")
public class CatalogoController {
    public record Categoria(Integer id, String nombre, boolean esTic) {}
    public record Publicacion(Integer id, String titulo, String descripcion,
                              String categoria, String modalidad, String estado) {}

    private static final List<String> CAMPOS = List.of(
            "name", "descripcion", "categoria_id", "modalidad", "estado");
    private final OdooClient odoo;

    public CatalogoController(OdooClient odoo) {
        this.odoo = odoo;
    }

    @GetMapping("/categorias")
    public List<Categoria> categorias() {
        return odoo.searchRead("sima.categoria", List.of(), List.of("name", "es_tic"), 0, 100)
                .stream()
                .map(m -> new Categoria((Integer) m.get("id"), (String) m.get("name"),
                        (Boolean) m.get("es_tic")))
                .toList();
    }

    @GetMapping("/publicaciones")
    public List<Publicacion> publicaciones(
            @RequestParam(required = false) String q,
            @RequestParam(required = false) Integer categoriaId,
            @RequestParam(required = false) String modalidad,
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "20") int size) {
        List<Object> domain = new ArrayList<>();
        domain.add(List.of("estado", "=", "disponible"));
        if (q != null) domain.add(List.of("name", "ilike", q));
        if (categoriaId != null) domain.add(List.of("categoria_id", "=", categoriaId));
        if (modalidad != null) domain.add(List.of("modalidad", "=", modalidad));
        int limit = Math.clamp(size, 1, 50);
        return odoo.searchRead("sima.publicacion", domain, CAMPOS, Math.max(page, 0) * limit, limit)
                .stream().map(this::toDto).toList();
    }

    @GetMapping("/publicaciones/{id}")
    public Publicacion detalle(@PathVariable int id) {
        var domain = List.of(List.of("id", "=", id), List.of("estado", "!=", "borrador"),
                List.of("estado", "!=", "retirada"));
        return odoo.searchRead("sima.publicacion", domain, CAMPOS, 0, 1).stream()
                .findFirst().map(this::toDto)
                .orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND));
    }

    // Odoo devuelve false en campos vacíos y [id, nombre] en los many2one
    private Publicacion toDto(Map<String, Object> m) {
        return new Publicacion((Integer) m.get("id"), (String) m.get("name"),
                m.get("descripcion") instanceof String s ? s : null,
                (String) ((List<?>) m.get("categoria_id")).get(1),
                (String) m.get("modalidad"), (String) m.get("estado"));
    }
}
