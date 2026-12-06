+++
title = "SaveArmoryBuild"
api_version = "101051"
category = "General"
+++

# SaveArmoryBuild

Saves an armory build to the armory at the specified index.

## Signature

```lua
SaveArmoryBuild(*luaindex* _buildIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| buildIndex | luaindex | The index of the build to save. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SaveArmoryBuild(dialog.data.selectedBuildIndex)
