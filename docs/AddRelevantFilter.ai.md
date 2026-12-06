+++
title = "AddRelevantFilter"
api_version = "101051"
category = "General"
+++

# AddRelevantFilter

Adds a relevant filter to the AddOn Manager for a specific addon name.

## Signature

```lua
AddOnManager:AddRelevantFilter(string relevantFilter)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| relevantFilter | string | A filter created by `CreateAddOnFilter` for a specific addon name. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
AddOnManager:AddRelevantFilter(CreateAddOnFilter("MyAddon"))
