import pytest

def pytest_addoption(parser):
    parser.addoption(
        "--api-url", 
        action="append", 
        default=[], 
        help="Run tests for specific API URLs"
    )

def pytest_collection_modifyitems(config, items):
    api_urls = config.getoption("--api-url")
    if not api_urls:
        # If no --api-url flag is provided, run all tests normally
        return
    
    selected_items = []
    deselected_items = []
    
    for item in items:
        # Find the 'api' marker on the test
        api_marker = item.get_closest_marker("api")
        
        # Check if the test has the marker and if its first argument is in our requested list
        if api_marker and api_marker.args and api_marker.args[0] in api_urls:
            selected_items.append(item)
        else:
            deselected_items.append(item)
            
    items[:] = selected_items
    config.hook.pytest_deselected(items=deselected_items)

def pytest_configure(config):
    config.addinivalue_line("markers", "api(url): mark test to run only for specific api url")
