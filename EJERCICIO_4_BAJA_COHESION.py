# BAJA COHESION (Ejemplo incorrecto)
# Una sola clase hace todo: genera guion, genera voz y renderiza video.
# Si cambia cualquiera de esas responsabilidades, hay que modificar esta misma clase.


class PipelineBajaCohesion:
    def run(self, topic: str) -> str:
        # 1) Generar guion
        script = f"Guion sobre: {topic}"

        # 2) Generar voz
        voice_file = "voz.wav"

        # 3) Renderizar video
        video_file = "video.mp4"

        print("OK:", video_file)
        return video_file


def main():
    PipelineBajaCohesion().run("Julio Cesar")


if __name__ == "__main__":
    main()
