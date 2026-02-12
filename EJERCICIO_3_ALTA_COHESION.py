# ALTA COHESION (Ejemplo correcto)
# Cada clase tiene una sola responsabilidad.
# Si cambia el formato del guion, solo se modifica SimpleScript.
# Si cambia el proveedor de voz, solo se modifica SimpleVoice.
# Si cambia el motor de render, solo se modifica SimpleRenderer.


# Solo genera el guion
class SimpleScript:
    def generate(self, topic: str) -> str:
        return f"Guion sobre: {topic}"


# Solo genera la voz
class SimpleVoice:
    def generate(self, script: str) -> str:
        return "voz.wav"


# Solo renderiza el video
class SimpleRenderer:
    def render(self, voice_file: str) -> str:
        return "video.mp4"


# Solo orquesta el flujo, no hace el trabajo de las otras clases
class Pipeline:
    def __init__(self):
        self.script = SimpleScript()
        self.voice = SimpleVoice()
        self.renderer = SimpleRenderer()

    def run(self, topic: str) -> str:
        guion = self.script.generate(topic)
        voz = self.voice.generate(guion)
        video = self.renderer.render(voz)
        print("OK:", video)
        return video


def main():
    Pipeline().run("Julio Cesar")


if __name__ == "__main__":
    main()
