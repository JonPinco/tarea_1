# ALTO ACOPLAMIENTO (Ejemplo incorrecto)
# VideoPipeline crea directamente FFmpegEncoder dentro de la clase.
# Si se quiere usar otro encoder, hay que modificar VideoPipeline.


class FFmpegEncoder:
    def encode(self, input_file: str, output_file: str) -> None:
        print(f"[FFmpeg] Encoding {input_file} -> {output_file}")


# Acoplamiento fuerte: decide la implementacion dentro de la clase
class VideoPipeline:
    def __init__(self):
        self.encoder = FFmpegEncoder()  # amarrado a una implementacion concreta

    def run(self, raw: str) -> str:
        out = raw.replace(".mp4", "_encoded.mp4")
        self.encoder.encode(raw, out)
        return out


def main():
    pipeline = VideoPipeline()
    pipeline.run("input.mp4")


if __name__ == "__main__":
    main()
