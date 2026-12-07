plugins { id("com.android.application"); id("org.jetbrains.kotlin.android") }

android {
    namespace = "mx.logiruta.conductor"
    compileSdk = 36
    defaultConfig {
        applicationId = "mx.logiruta.conductor"
        minSdk = 26
        targetSdk = 36
        versionCode = (System.getenv("BUILD_NUMBER") ?: "1").toInt()
        versionName = "1.0.0"
    }
    signingConfigs {
        create("release") {   // secretos inyectados por CI, nunca en Git
            storeFile = file(System.getenv("KEYSTORE_PATH") ?: "debug.jks")
            storePassword = System.getenv("KEYSTORE_PASSWORD")
            keyAlias = System.getenv("KEY_ALIAS")
            keyPassword = System.getenv("KEY_PASSWORD")
        }
    }
    buildTypes {
        release {
            isMinifyEnabled = true
            isShrinkResources = true
            signingConfig = signingConfigs.getByName("release")
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"))
        }
    }
}
