+++
title = "GetMaxRecipeIngredients"
api_version = "101051"
category = "General"
+++

# GetMaxRecipeIngredients

Returns the maximum number of ingredients allowed for a recipe.

## Signature

```lua
GetMaxRecipeIngredients()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxIngredients | integer | The maximum number of ingredients allowed for a recipe. |

## Example

```lua
for i = 1, GetMaxRecipeIngredients() do
    local control = CreateControlFromVirtual("$(parent)Slot", self.ingredientRowsContainer, "ZO_ProvisionerSlotRow", i)
    table.insert(self.ingredientRows, ZO_ProvisionerRow:New(self, control))
end
