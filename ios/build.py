from pathlib import Path
import json

here = Path(__file__).resolve().parent
library = (here.parent / 'Stash.html').read_text().split('<script>',1)[1].split('</script>',1)[0]
source = ('const yaml = (() => { const exports = {}, module = {exports};\n' +
          library + '\nreturn module.exports; })();\n' + (here/'main.js').read_text())
package = dict(name='TikTok Stash', script=source, icon=dict(color='teal',glyph='music'),
               always_run_in_app=True, share_sheet_inputs=[])
(here/'TikTok.scriptable').write_text(json.dumps(package,ensure_ascii=False,indent=2))
