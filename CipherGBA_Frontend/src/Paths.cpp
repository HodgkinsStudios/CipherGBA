// Created by Jacob Hodgkins.
#include "pixelgba/Paths.hpp"
#include <array>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <pwd.h>
#include <unistd.h>
namespace pixelgba {
Paths Paths::discover() {
    std::array<char, 4096> exe{};
    const auto count = readlink("/proc/self/exe", exe.data(), exe.size() - 1);
    const auto directory = count > 0
        ? std::filesystem::path(std::string(exe.data(), static_cast<std::size_t>(count))).parent_path()
        : std::filesystem::current_path();
    Paths p{};
    p.executableDirectory = directory;
    const char* envHome = std::getenv("HOME");
    std::filesystem::path home = envHome ? envHome : "";
    if (!home.is_absolute()) {
        const auto* account = getpwuid(getuid());
        home = account && account->pw_dir ? account->pw_dir : "";
    }
    if (!home.is_absolute()) throw std::runtime_error("Cannot determine the user's home directory");
    p.dataDirectory = home / ".local" / "share" / "HodgkinsStudios" / "CipherGBA";
    p.biosFile = p.dataDirectory / "bios" / "gba_bios.bin";
    p.inputConfig = p.dataDirectory / "config" / "input.map";
    return p;
}
void Paths::initialize() const {
    namespace fs = std::filesystem;
    static constexpr const char* categories[]{"bios","saves","config","states","tas","cheats","screenshots","recordings"};
    for (const auto* category : categories) fs::create_directories(dataDirectory / category);
    const auto legacy = executableDirectory / "CipherGBA_Data";
    const auto marker = dataDirectory / "config" / "legacy-import-v1.done";
    if (fs::exists(marker) || fs::is_symlink(legacy) || !fs::is_directory(legacy)) return;
    // Stage each regular file on the destination filesystem and publish without overwriting.
    for (const auto* category : categories) {
        const auto source = legacy / category;
        if (fs::is_symlink(source) || !fs::is_directory(source)) continue;
        for (const auto& entry : fs::recursive_directory_iterator(source)) {
            if (!fs::is_regular_file(entry.symlink_status())) continue;
            const auto target = dataDirectory / category / entry.path().lexically_relative(source);
            if (fs::exists(fs::symlink_status(target))) {
                std::cerr << "CipherGBA: legacy import kept existing " << target << '\n';
                continue;
            }
            fs::create_directories(target.parent_path());
            auto temporary = (target.parent_path() / ".cgba-import-XXXXXX").string();
            const int fd = mkstemp(temporary.data());
            if (fd < 0) throw std::runtime_error("Cannot stage legacy file: " + target.string());
            close(fd);
            try {
                fs::copy_file(entry.path(), temporary, fs::copy_options::overwrite_existing);
                std::error_code ec;
                fs::create_hard_link(temporary, target, ec);
                if (ec && ec != std::errc::file_exists) throw fs::filesystem_error("Legacy import", target, ec);
                fs::remove(temporary);
            } catch (...) {
                std::error_code ignored; fs::remove(temporary, ignored); throw;
            }
        }
    }
    std::ofstream done(marker, std::ios::app);
    done << legacy.string() << '\n';
    done.close();
    if (!done) throw std::runtime_error("Cannot record legacy import completion");
    std::cerr << "CipherGBA: legacy data imported from " << legacy << "; original retained.\n";
}
}
