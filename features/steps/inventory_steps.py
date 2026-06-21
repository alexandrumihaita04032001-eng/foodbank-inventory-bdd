from behave import given, when, then
from inventory_system import FoodBankInventory

@given('the food bank inventory has {initial_stock:d} food parcels in stock')
def step_impl_given(context, initial_stock):
    context.system = FoodBankInventory(initial_stock=initial_stock)
    context.error_message = None
    context.success_message = None

@when('a volunteer requests to distribute {quantity:d} parcels to a family')
def step_impl_when(context, quantity):
    try:
        context.success_message = context.system.distribute(quantity)
    except Exception as e:
        context.error_message = str(e)

@then('the distribution should be successful')
def step_impl_then_success(context):
    assert context.success_message is not None, "Expected success, but execution failed."
    assert context.error_message is None, f"Unexpected error occurred: {context.error_message}"

@then('the distribution should fail with an error message "{expected_error}"')
def step_impl_then_fail(context, expected_error):
    assert context.error_message == expected_error, f"Expected '{expected_error}', got '{context.error_message}'"

@then('the remaining stock should be {expected_stock:d} food parcels')
@then('the remaining stock should still be {expected_stock:d} food parcels')
def step_impl_then_stock_check(context, expected_stock):
    assert context.system.stock == expected_stock, f"Expected {expected_stock} parcels, but got {context.system.stock}"