global.window={};global.document={body:null};
['i18n','pages-i18n','more-i18n'].forEach(f=>require('../public/js/'+f+'.js'));
require('fs').writeFileSync(__dirname+'/i18n.json',JSON.stringify(window.I18N));
