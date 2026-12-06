+++
title = "DoesFurnitureThemeShowInBrowser"
api_version = "101051"
category = "General"
+++

# DoesFurnitureThemeShowInBrowser

Checks whether a specific furniture theme type should be displayed in the browser.

## Signature

```lua
DoesFurnitureThemeShowInBrowser([FurnitureThemeType|#FurnitureThemeType] furnitureTheme)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureTheme | [FurnitureThemeType|#FurnitureThemeType] | The furniture theme type to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| showInBrowser | bool | True if the theme shows in the browser, false otherwise. |

## Example

```lua
for furnitureTheme = FURNITURE_THEME_TYPE_ITERATION_BEGIN, FURNITURE_THEME_TYPE_ITERATION_END do
    if DoesFurnitureThemeShowInBrowser(furnitureTheme) then
        -- Logic to add item
    end
end
