+++
title = "GetCrownCratePackNormalTexture"
api_version = "101051"
category = "General"
+++

# GetCrownCratePackNormalTexture

Retrieves the normal texture path for a specific Crown Crate pack.

## Signature

```lua
GetCrownCratePackNormalTexture(crateId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| crateId | integer | The ID of the Crown Crate pack. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| normalImage | textureName | The path to the normal texture image for the crate. |

## Example

```lua
local normalTexture = GetCrownCratePackNormalTexture(visualCrateId)
