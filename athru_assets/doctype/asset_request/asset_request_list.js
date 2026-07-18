frappe.listview_settings['Asset Request'] = {
    refresh: function(doclist) {
        if (doclist.page && doclist.page.list) {
            var deleteOption = doclist.page.list.actions.find(action => action.label === 'Delete');
            var checkedItems = doclist.get_checked_items();
            if (checkedItems.length > 0) {
                deleteOption.hide();
            } else {
                deleteOption.show();
            }
        }
    }
};

