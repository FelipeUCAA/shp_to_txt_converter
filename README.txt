==============================
 CONVERSOR SHP → TXT TOPODAC
==============================

Este pacote permite converter arquivos Shapefile (.shp) para o formato TXT compatível com o TopoCAD 2000,
utilizando uma integração simples com AutoLISP.

------------------------------
✅ CONTEÚDO DO PACOTE (.zip)
------------------------------
- shp_to_txt_converter.exe        → Conversor principal (executável)
- converte_shape_para_txt.lsp     → Script AutoLISP de integração
- README.txt                      → Este manual de instruções

------------------------------
🛠️ COMO UTILIZAR NO TOPOCAD
------------------------------
1. Abra o TopoCAD 2000.

2. Carregue o LISP com o comando:
   (load "C:/CAMINHO/DA/PASTA/converte_shape_para_txt.lsp")

   *Substitua o caminho conforme onde você extraiu os arquivos.*

3. Execute o comando:
   CONVERTE_SHAPE_TO_TXT

4. Uma janela será aberta para:
   - Selecionar o arquivo `.shp` (o `.dbf` e `.shx` devem estar na mesma pasta).
   - Escolher onde salvar o arquivo `.txt`.

5. Após a conversão, será exibida a mensagem:
   Conversão concluída.
   Arquivo salvo em: C:\...

------------------------------
⚠️ REQUISITOS
------------------------------
- TopoCAD 2000 com suporte a comandos AutoLISP.
- Windows com permissão para executar arquivos `.exe`.
- Os arquivos `.shp`, `.dbf` e `.shx` devem estar juntos na mesma pasta.

------------------------------
📞 SUPORTE
------------------------------
Em caso de erro ou dúvida, verifique se:
- O caminho do `.lsp` está correto.
- O `.shp` possui os arquivos auxiliares `.dbf` e `.shx`.
- O executável não foi movido ou excluído.
- Se nada funcionar, contatar diretamente comigo.
