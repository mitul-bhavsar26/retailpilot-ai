
def test_inventory_repositories_can_be_imported():
    from app.repositories.inventory_repository import (
        create_inventory,
        get_inventory_by_id,
        get_inventory_by_store_and_product,
        update_inventory_quantity
    )

    from app.repositories.inventory_movement_repository import (
        create_inventory_movement,
        get_inventory_movements,
        get_inventory_movements_by_store
    )

    assert callable(create_inventory)
    assert callable(get_inventory_by_id)
    assert callable(get_inventory_by_store_and_product)
    assert callable(update_inventory_quantity)

    assert callable(create_inventory_movement)
    assert callable(get_inventory_movements)
    assert callable(get_inventory_movements_by_store)
