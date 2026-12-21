def summarize_orders(orders: list) -> dict:
    """
    `orders` is a list of order dictionaries. Each has the form
      {"customer": <string>, "items": {<sku string>: <quantity int>, ...}}
    The "items" dictionary may be empty. Some orders may be for
    the same customer, and different orders may include the same
    sku.

    Return a dictionary with exactly these keys:

      "units_by_customer": dict mapping each customer to the
          total quantity across ALL of that customer's orders.
          A customer whose orders are all empty is still
          present, with 0.
      "units_by_sku": dict mapping each sku to its total
          quantity across all orders.
      "top_sku": the sku with the largest total quantity. If
          several tie, the one that is alphabetically first. If
          there are no skus at all, None.
      "customers_by_sku": dict mapping each sku to a SORTED list
          of the distinct customers who ordered it (each
          customer listed once).
      "customers_by_initial": dict mapping the UPPERCASE first
          letter of each customer to a SORTED list of the
          distinct customers with that initial. Customers with
          an empty string as their label are ignored here.

    `orders` and everything inside it must not be modified, and
    no list in the result may be shared between two keys.
    """
    units_by_customer,units_by_sku={},{}
    top_sku=None
    customers_by_sku,customers_by_initial={},{}
    for order in orders:
        sum=0
        cust=order["customer"]
        if cust!="" and cust not in customers_by_initial.get(cust[0].upper(),[]):
            customers_by_initial.setdefault(cust[0].upper(),[]).append(cust)
        if isinstance(order["items"],dict) and not order["items"]:
            units_by_customer.setdefault(cust,0)
            continue
        for key,val in order["items"].items():
            sum+=val
            units_by_sku[key]=units_by_sku.get(key,0)+val
            if cust not in customers_by_sku.get(key,[]):
                customers_by_sku.setdefault(key,[]).append(cust)
        units_by_customer[cust]=units_by_customer.get(cust,0)+sum
    m=0
    for key,val in units_by_sku.items():
        if m<val:
            m=val
            top_sku=key
        elif m==val and top_sku and key and top_sku.casefold()>key.casefold():
            top_sku=key
    for names in customers_by_sku.values():
        names.sort()
    for names in customers_by_initial.values():
        names.sort()
    return {"units_by_customer":units_by_customer,"units_by_sku":units_by_sku,"top_sku":top_sku,"customers_by_sku":customers_by_sku,"customers_by_initial":customers_by_initial}
