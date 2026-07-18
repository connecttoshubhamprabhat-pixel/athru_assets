frappe.ui.form.on('Employee', {
    refresh: function(frm) {
        frappe.call({
            method: 'frappe.client.get_list',
            args: {
                'doctype': 'Asset',
                'filters': {
                    'custodian': frm.doc.employee
                },
                'fields': ['name', 'asset_name']
            },
            callback: function(response) {
                //var assets_count = response.message.length;
                var assets_link = "/app/asset?custodian=" + frm.doc.employee;
                //var assets_html = '<a href="' + assets_link + '"> Allocated Assets (' + assets_count + ')</a>';
                var assets_count = response.message.length;
                var assets_html = '<a href="'+ assets_link +'">Allocated Assets (' + assets_count + ')</a>';
                //cur_frm.dashboard.add_section($('<div>').html(assets_html).get(0).outerHTML);
                
                cur_frm.dashboard.add_indicator(assets_html, function() {
                    frappe.set_route(assets_html);
                }, 'blue', 'Allocated Assets');
            }
        });
    }
});