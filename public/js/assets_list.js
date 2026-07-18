frappe.listview_settings['Asset'] = {
    onload: function(listview) {
        listview.page.add_inner_button(__('Show Assets without Custodian'), function() {
            var filters = {
                'custodian': ['=', '']
            };
            listview.set_filter(filters);
        });
    }
};
