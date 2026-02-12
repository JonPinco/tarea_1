# BAJO ACOPLAMIENTO (Ejemplo correcto)
# VideoPipeline depende de una abstraccion (Protocol), no de una clase concreta.
# Si se quiere cambiar de encoder, solo se pasa otro objeto, sin modificar VideoPipeline.

from typing import Protocol


# Contrato que define lo que debe tener un encoder
class Encoder(Protocol):
    def encode(self, input_file: str, output_file: str) -> None:
        ...


# Implementaciones concretas del encoder
class FFmpegEncoder:
    def encode(self, input_file: str, output_file: str) -> None:
        print(f"[FFmpeg] Encoding {input_file} -> {output_file}")


class MoviePyEncoder:
    def encode(self, input_file: str, output_file: str) -> None:
        print(f"[MoviePy] Encoding {input_file} -> {output_file}")


# Depende del contrato (Encoder), no de una clase concreta
class VideoPipeline:
    def __init__(self, encoder: Encoder):
        self.encoder = encoder

    def run(self, raw: str) -> str:
        out = raw.replace(".mp4", "_encoded.mp4")
        self.encoder.encode(raw, out)
        return out


def main():
    pipeline1 = VideoPipeline(FFmpegEncoder())
    pipeline1.run("input.mp4")

    pipeline2 = VideoPipeline(MoviePyEncoder())
    pipeline2.run("input.mp4")


if __name__ == "__main__":
    main()
