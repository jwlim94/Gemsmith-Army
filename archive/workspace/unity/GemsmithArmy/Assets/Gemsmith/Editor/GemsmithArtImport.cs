using UnityEditor;
using UnityEngine;

namespace Gemsmith.EditorTools
{
    // Art under Resources/Gemsmith is read pixel by pixel by the forge code, so it must be
    // readable, uncompressed, full size and without mipmaps. This sets that automatically on import.
    public class GemsmithArtImport : AssetPostprocessor
    {
        const string Root = "Assets/Gemsmith/Resources/Gemsmith/";

        void OnPreprocessTexture()
        {
            if (!assetPath.StartsWith(Root)) return;
            var ti = (TextureImporter)assetImporter;
            ti.textureType = TextureImporterType.Default;
            ti.isReadable = true;
            ti.mipmapEnabled = false;
            ti.npotScale = TextureImporterNPOTScale.None;
            ti.textureCompression = TextureImporterCompression.Uncompressed;
            ti.maxTextureSize = 4096;
            ti.alphaIsTransparency = !assetPath.Contains("/ids") && !assetPath.Contains("/soft");
            ti.sRGBTexture = !assetPath.Contains("/ids") && !assetPath.Contains("/soft");
            ti.wrapMode = TextureWrapMode.Clamp;
        }

        [MenuItem("Gemsmith/Fix art import settings")]
        static void Reimport()
        {
            AssetDatabase.ImportAsset("Assets/Gemsmith/Resources", ImportAssetOptions.ImportRecursive | ImportAssetOptions.ForceUpdate);
            Debug.Log("Gemsmith art reimported.");
        }
    }
}
