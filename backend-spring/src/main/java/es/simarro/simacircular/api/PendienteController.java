package es.simarro.simacircular.api;

import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.server.ResponseStatusException;

/** Endpoints del contrato aún sin implementar (ver docs/openapi.yaml). */
@RestController
@RequestMapping("/api/v1")
public class PendienteController {
    @RequestMapping(method = {RequestMethod.GET, RequestMethod.POST}, path = {
            "/auth/registro", "/auth/login", "/me", "/me/publicaciones", "/solicitudes",
            "/solicitudes/{id}/aceptar", "/solicitudes/{id}/rechazar",
            "/transacciones/{id}/entregar", "/transacciones/{id}/devolver",
            "/incidencias", "/retos", "/indicadores"})
    public void pendiente() {
        throw new ResponseStatusException(HttpStatus.NOT_IMPLEMENTED);
    }

    @PostMapping("/publicaciones")
    public void publicar() {
        pendiente();
    }
}
