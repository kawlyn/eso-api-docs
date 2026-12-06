+++
title = "IsDigSpotRadarLimited"
api_version = "101051"
category = "General"
+++

# IsDigSpotRadarLimited

Checks whether the dig spot radar feature is limited.

## Signature

```lua
IsDigSpotRadarLimited()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isLimited | bool | Returns `true` if the dig spot radar is limited, otherwise `false`. |

## Example

```lua
if IsDigSpotRadarLimited() then
    self.radarCountControl:SetHidden(false)
end
