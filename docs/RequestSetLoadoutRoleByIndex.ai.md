+++
title = "RequestSetLoadoutRoleByIndex"
api_version = "101051"
category = "General"
+++

# RequestSetLoadoutRoleByIndex

Requests setting the active loadout role to the role at the specified index.

## Signature

```lua
RequestSetLoadoutRoleByIndex(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the loadout role to set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | VengeanceActionResult | The result of the request. |

## Example

```lua
RequestSetLoadoutRoleByIndex(self.selectedLoadoutIndex)
