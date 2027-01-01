use analizador_secuencia_masa_cr::analizar_secuencia;
fn main() {
    let seq = std::env::args().nth(1).unwrap_or_else(|| "GHK".to_string());
    match analizar_secuencia(&seq) {
        Ok(r) => println!("{:#?}", r),
        Err(e) => { eprintln!("Error: {}", e); std::process::exit(1); }
    }
}
